import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_postgres.vectorstores import PGVector
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

load_dotenv()

CONNECTION_STRING = f"postgresql+psycopg2://{os.getenv('DATABASE_USER')}:{os.getenv('DATABASE_PASSWORD')}@{os.getenv('DATABASE_URL')}/{os.getenv('DATABASE_NAME')}"
COLLECTION_NAME = "pdf_knowledge_base"

PROMPT_TEMPLATE = """
CONTEXTO:
{context}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

PERGUNTA DO USUÁRIO:
{question}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

def get_embeddings():
    provider = os.getenv("LLM_PROVIDER", "GEMINI").upper()
    
    if provider == "OPENAI":
        return OpenAIEmbeddings(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            model=os.getenv('OPENAI_EMBEDDING_MODEL') 
        )
    else:
        return GoogleGenerativeAIEmbeddings(
            model=os.getenv('GOOGLE_EMBEDDING_MODEL'),
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

def get_llm():
    provider = os.getenv("LLM_PROVIDER", "GEMINI").upper()
    
    if provider == "OPENAI":
        return ChatOpenAI(
            model=os.getenv("OPENAI_LLM_MODEL"),
            api_key=os.getenv("OPENAI_API_KEY")
        )
    else:
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_LLM_MODEL"),
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

def search_prompt():
    try:
        # Configurar Embeddings e VectorStore
        embeddings = get_embeddings()
        
        vectorstore = PGVector(
            collection_name=COLLECTION_NAME,
            connection=CONNECTION_STRING,
            embeddings=embeddings,
            use_jsonb=True
        )

        # Configurar o LLM 
        llm = get_llm()

        # Criar o Prompt Customizado
        prompt = PromptTemplate(
            template=PROMPT_TEMPLATE,
            input_variables=["context", "question"]
        )

        # --- BLOCO DE DEPURAÇÃO (DEBUG) ---
        # print("\n--- DEBUG: BUSCA SEMÂNTICA ---")
        # pergunta_teste = "faça um resumo do documento disponivel"
        # docs_and_scores = vectorstore.similarity_search_with_score(pergunta_teste, k=10)
        
        # for doc, score in docs_and_scores:
        #     # No PGVector (L2 distance), quanto MENOR o score, mais próximo o texto é da pergunta
        #     print(f"[Score: {score:.4f}] Conteúdo: {doc.page_content[:150]}...")
        #     print(f"Fonte: {doc.metadata.get('source', 'N/A')} - Página: {doc.metadata.get('page', 'N/A')}")
        #     print("-" * 30)
        # ----------------------------------

        # Criar a Chain de busca
        chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=vectorstore.as_retriever(search_kwargs={"k": 10}),
            chain_type_kwargs={"prompt": prompt}
        )
        
        return chain

    except Exception as e:
        print(f"Erro ao inicializar search_prompt: {e}")
        return None