# Desafio MBA Engenharia de Software com IA - Full Cycle


## 🛠️ Configuração do Ambiente de Desenvolvimento

Siga os passos abaixo para preparar seu ambiente e rodar o projeto localmente.

### 1. Clonar o Repositório
```bash
git clone [https://github.com/rodrigo-silva-github/mba-ia-ingestao-busca.git](https://github.com/rodrigo-silva-github/mba-ia-ingestao-busca.git)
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

### 5. Executar o Projeto
Para iniciar a aplicação, execute:
```bash
python main.py
```

### 5.1 Comandos Úteis
Após finalizar o projeto, desative o ambiente virtual:

```bash
deactivate
```
