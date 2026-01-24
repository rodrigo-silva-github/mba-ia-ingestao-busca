import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_postgres.vectorstores import PGVector
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

load_dotenv()

# Configurações de Conexão (Mesmas do ingest.py)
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

def search_prompt():
    try:
        # 1. Configurar Embeddings e VectorStore
        embeddings = GoogleGenerativeAIEmbeddings(model=os.getenv('GOOGLE_EMBEDDING_MODEL'))
        
        vectorstore = PGVector(
            collection_name=COLLECTION_NAME,
            connection=CONNECTION_STRING,
            embeddings=embeddings,
            use_jsonb=True
        )

        # --- BLOCO DE DEPURAÇÃO (DEBUG) ---
        print("\n--- DEBUG: BUSCA SEMÂNTICA ---")
        pergunta_teste = "faça um resumo do documento disponivel"
        docs_and_scores = vectorstore.similarity_search_with_score(pergunta_teste, k=3)
        
        for doc, score in docs_and_scores:
            # No PGVector (L2 distance), quanto MENOR o score, mais próximo o texto é da pergunta
            print(f"[Score: {score:.4f}] Conteúdo: {doc.page_content[:150]}...")
            print(f"Fonte: {doc.metadata.get('source', 'N/A')} - Página: {doc.metadata.get('page', 'N/A')}")
            print("-" * 30)
        # ----------------------------------

        # 2. Configurar o LLM (Gemini)
        llm = ChatGoogleGenerativeAI(
            model=os.getenv('GOOGLE_LLM_MODEL'), 
            temperature=0, # Temperatura 0 para evitar alucinações
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

        # 3. Criar o Prompt Customizado
        prompt = PromptTemplate(
            template=PROMPT_TEMPLATE,
            input_variables=["context", "question"]
        )

        # 4. Criar a Chain de busca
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