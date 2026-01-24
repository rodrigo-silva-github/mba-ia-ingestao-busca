import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_openai import OpenAIEmbeddings
from langchain_postgres.vectorstores import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

CONNECTION_STRING = f"postgresql+psycopg2://{os.getenv('DATABASE_USER')}:{os.getenv('DATABASE_PASSWORD')}@{os.getenv('DATABASE_URL')}/{os.getenv('DATABASE_NAME')}"
COLLECTION_NAME = "pdf_knowledge_base"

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

def ingest_pdf():
    print(f"--- Iniciando a carga do PDF ({os.getenv('LLM_PROVIDER')} + Postgres) ---")
    print(f"pdf path={PDF_PATH}")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    # Dividir o texto em partes menores
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    docs = text_splitter.split_documents(documents)

    # recupera o embeddings de acordo com a LLM configurada
    embeddings = get_embeddings()

    PGVector.from_documents(
        documents=docs,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
        use_jsonb=True,
    )
    print("PDF processado e salvo com sucesso!")


if __name__ == "__main__":
    ingest_pdf()