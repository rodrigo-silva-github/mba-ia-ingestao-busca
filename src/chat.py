import os
from dotenv import load_dotenv
from search import search_prompt

load_dotenv()

def main():
    print(f"--- Inicializando Chat com PDF ({os.getenv('LLM_PROVIDER')} + Postgres) ---")
    chain = search_prompt()

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return
    
    print("Chat pronto! Digite 'sair' para encerrar.")
    
    while True:
        pergunta = input("\nSua pergunta: ")
        
        if pergunta.lower() in ["sair", "exit", "quit"]:
            print("Encerrando chat...")
            break
            
        if not pergunta.strip():
            continue

        try:
            resposta = chain.invoke({"query": pergunta})
            
            print(f"\n🤖 Resposta: {resposta['result']}")
            
        except Exception as e:
            print(f"Erro ao processar pergunta: {e}")

if __name__ == "__main__":
    main()