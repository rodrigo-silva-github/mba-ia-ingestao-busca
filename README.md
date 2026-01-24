# Desafio MBA Engenharia de Software com IA - Full Cycle


## 🛠️ Configuração do Ambiente para Execução

Siga os passos abaixo para preparar seu ambiente e rodar o projeto localmente.

### 1. Clonar o Repositório
```bash
git clone https://github.com/rodrigo-silva-github/mba-ia-ingestao-busca.git
cd mba-ia-ingestao-busca
```

### 2. Criar o Ambiente Virtual
Recomenda-se o uso de um ambiente virtual para isolar as dependências:

```bash
python -m venv venv
```

### 3. Ativar o Ambiente Virtual
Ative o ambiente de acordo com o seu sistema operacional:

Windows (PowerShell)
```bash
.\venv\Scripts\Activate.ps1
```
Windows (Prompt de Comando/CMD)
```bash
venv\Scripts\activate
```
Linux ou macOS
```bash
source venv/bin/activate
```

### 4. Instalar as Dependências
Com o ambiente virtual ativo, instale os pacotes necessários:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Atualizar o arquivo de configuração do projeto
Crie uma cópia do do arquivo .env.example e atualize os valores de acordo, explicação no próprio arquivo
```bash
cp .env.example .env
```

### 6. Executar o Projeto
Para iniciar a aplicação, execute:
```bash
docker compose up -d
### execute o ingest para fazer a carga do documento a ser pesquisado
python src/ingest.py
### após carga do documento, execute o chat para busca no arquivo
python src/chat.py
```

### 6.1 Comandos Úteis

Caso exista troca de LLM durante o teste, é necessário fazer a limpeza dos dados no postgres e uma nova execução do ingest (por conta da forma diferente que o Embedding do Gemini e OPENAI convertem os dados em vetores)

```bash
python src/reset_db.py
```

Após finalizar o projeto, desative o ambiente virtual:

```bash
deactivate
```
