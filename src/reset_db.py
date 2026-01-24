import os
from dotenv import load_dotenv
from langchain_postgres.vectorstores import PGVector
from sqlalchemy import create_engine, text

load_dotenv()

# Configurações
CONNECTION_STRING = f"postgresql+psycopg2://{os.getenv('DATABASE_USER')}:{os.getenv('DATABASE_PASSWORD')}@{os.getenv('DATABASE_URL')}/{os.getenv('DATABASE_NAME')}"
COLLECTION_NAME = "pdf_knowledge_base"

def reset_vector_store():
    try:
        engine = create_engine(CONNECTION_STRING)
        
        with engine.connect() as connection:
            print(f"🧹 Limpando coleção: {COLLECTION_NAME}...")
            
            # O PGVector armazena em duas tabelas principais: 
            # langchain_pg_collection (a coleção) e langchain_pg_embedding (os vetores)
            # Ao deletar a coleção, os embeddings associados são removidos em cascata.
            query = text("DELETE FROM langchain_pg_collection WHERE name = :name")
            connection.execute(query, {"name": COLLECTION_NAME})
            connection.commit()
            
        print("✅ Banco de dados limpo com sucesso! Você pode rodar o ingest.py agora.")
        
    except Exception as e:
        print(f"❌ Erro ao limpar o banco: {e}")

if __name__ == "__main__":
    confirm = input("Isso apagará todos os documentos ingeridos. Continuar? (s/n): ")
    if confirm.lower() == 's':
        reset_vector_store()
    else:
        print("Operação cancelada.")