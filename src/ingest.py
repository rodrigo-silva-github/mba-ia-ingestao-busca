import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres.vectorstores import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

CONNECTION_STRING = f"postgresql+psycopg2://{os.getenv('DATABASE_USER')}:{os.getenv('DATABASE_PASSWORD')}@{os.getenv('DATABASE_URL')}/{os.getenv('DATABASE_NAME')}"
COLLECTION_NAME = "pdf_knowledge_base"

def ingest_pdf():
    # Carregar o PDF
    print(f"pdf path={PDF_PATH}")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    # Dividir o texto em partes menores (essencial para LLMs)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    docs = text_splitter.split_documents(documents)

    # Embeddings do Gemini
    embeddings = GoogleGenerativeAIEmbeddings(model=f"{os.getenv('GOOGLE_EMBEDDING_MODEL')}")

    PGVector.from_documents(
        documents=docs,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
        use_jsonb=True, # Isso resolve o segundo aviso do erro
    )
    print("PDF processado e salvo com sucesso!")


if __name__ == "__main__":
    ingest_pdf()