# 🚀 API Lex - Gestão de Tarefas (Task Management)

Projeto de uma API robusta para gestão de tarefas, desenvolvida com foco em **Qualidade de Software (QA)** e boas práticas de desenvolvimento backend.

## 🛠️ Tecnologias Utilizadas
* **Python 3.14**
* **FastAPI** (Framework moderno e rápido)
* **SQLAlchemy** (ORM para persistência de dados)
* **SQLite** (Banco de Dados leve)
* **Uvicorn** (Servidor ASGI)

## 🔍 Diferenciais de QA (O que foi testado)
Este projeto não apenas executa funções básicas, mas contempla validações essenciais de qualidade:
- **Tratamento de Erros:** Respostas HTTP 404 customizadas para recursos não encontrados.
- **Persistência Real:** Diferente de APIs em memória, os dados são salvos em um banco SQL.
- **Validação de Contrato:** Uso de JSON estruturado para entrada e saída de dados.

## 🚀 Como Rodar o Projeto
1. Clone o repositório: `git clone <seu-link-aqui>`
2. Crie o ambiente virtual: `python -m venv venv`
3. Ative a venv: `.\venv\Scripts\activate` (Windows)
4. Instale as dependências: `pip install -r requirements.txt`
5. Inicie o servidor: `python -m uvicorn main:app --reload`

Accesse a documentação interativa em: `http://127.0.0.1:8000/docs`