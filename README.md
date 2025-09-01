# WorkoutAPI - API para Competição de Crossfit

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy)

## 📝 Descrição

**WorkoutAPI** é uma API RESTful desenvolvida em Python com FastAPI, projetada para gerenciar os dados de uma competição de Crossfit. O projeto permite o cadastro e a consulta de atletas, categorias e centros de treinamento, implementando funcionalidades essenciais como filtros, paginação e tratamento de exceções.

Este projeto foi desenvolvido como parte do Santander Bootcamp 2025, utilizando uma abordagem moderna de desenvolvimento com containerização para garantir um ambiente consistente e de fácil execução.

## ✨ Funcionalidades

-   **Gerenciamento de Atletas**: CRUD completo para atletas.
-   **Gerenciamento de Categorias**: CRUD completo para as categorias da competição (ex: Scale, Intermediário, RX).
-   **Gerenciamento de Centros de Treinamento**: CRUD completo para os CTs participantes.
-   **Filtros**: Possibilidade de consultar atletas por `nome` e `CPF`.
-   **Respostas Customizadas**: O endpoint de consulta de atletas retorna informações enriquecidas com os nomes da categoria e do centro de treinamento.
-   **Tratamento de Exceções**: A API possui um tratamento específico para evitar o cadastro de atletas com CPF duplicado, retornando um status code e mensagem apropriados.
-   **Paginação**: Implementação de paginação com `limit` e `offset` para consulta de grandes volumes de dados.

## 🛠️ Tecnologias Utilizadas

-   **Linguagem**: Python 3.11
-   **Framework**: FastAPI
-   **Banco de Dados**: SQLite (para simplicidade e portabilidade)
-   **ORM**: SQLAlchemy
-   **Validação de Dados**: Pydantic
-   **Servidor ASGI**: Uvicorn
-   **Containerização**: Docker e Docker Compose
-   **Gerenciamento de Ambiente (Local)**: `pyenv`

## 🚀 Como Executar o Projeto

Existem duas maneiras de executar o projeto: utilizando Docker (recomendado) ou localmente com um ambiente Python.

### Pré-requisitos

-   [Git](https://git-scm.com/)
-   [Docker](https://www.docker.com/get-started) e [Docker Compose](https://docs.docker.com/compose/install/)
-   [pyenv](https://github.com/pyenv/pyenv) (apenas para execução local)

---

### 1. Executando com Docker (Recomendado)

Este é o método mais simples e garante que a aplicação rode em um ambiente isolado e consistente.

1.  **Clone o repositório:**
    ```bash
    git clone <url-do-seu-repositorio>
    cd workout-api
    ```

2.  **Crie o arquivo de ambiente:**
    Crie um arquivo chamado `.env` na raiz do projeto com o seguinte conteúdo:
    ```
    DATABASE_URL="sqlite:////app/data/workout.db"
    ```

3.  **Crie o diretório de dados:**
    Este diretório será usado para persistir o arquivo do banco de dados SQLite.
    ```bash
    mkdir data
    ```

4.  **Construa e inicie os containers:**
    ```bash
    docker compose up --build
    ```

5.  **Acesse a API:**
    A aplicação estará disponível em `http://localhost:8000`.

---

### 2. Executando Localmente (Para Desenvolvimento)

Este método é útil para desenvolvimento e depuração diretamente na sua máquina.

1.  **Clone o repositório e navegue até ele:**
    ```bash
    git clone <url-do-seu-repositorio>
    cd workout-api
    ```

2.  **Configure o ambiente Python com `pyenv`:**
    ```bash
    pyenv install 3.11.5
    pyenv local 3.11.5
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Crie o arquivo de ambiente `.env`:**
    ```
    DATABASE_URL="sqlite:///./workout.db"
    ```

5.  **Inicie o servidor:**
    ```bash
    uvicorn app.main:app --reload
    ```

6.  **Acesse a API:**
    A aplicação estará disponível em `http://localhost:8000`.

## 📖 Endpoints da API

Após iniciar a aplicação, a documentação interativa (Swagger UI) gerada automaticamente pelo FastAPI estará disponível. Nela, você pode visualizar e testar todos os endpoints.

-   **URL da Documentação**: [**http://localhost:8000/docs**](http://localhost:8000/docs)

**Recursos disponíveis:**
-   `/v1/atletas/`
-   `/v1/categorias/`
-   `/v1/centros_treinamento/`

## 📁 Estrutura do Projeto

```
workout-api/
├── app/
│   ├── __init__.py
│   ├── main.py             # Ponto de entrada da aplicação FastAPI
│   ├── database.py         # Configuração da conexão com o banco de dados
│   ├── configs/
│   │   └── settings.py     # Configurações de ambiente com Pydantic
│   ├── models/
│   │   └── models.py       # Modelos da base de dados (SQLAlchemy)
│   ├── schemas/
│   │   └── schemas.py      # Schemas de dados (Pydantic)
│   └── routers/
│       └── v1/
│           ├── atleta.py
│           ├── categoria.py
│           └── centro_treinamento.py
├── .env                    # Arquivo de variáveis de ambiente (local)
├── Dockerfile              # Instruções para construir a imagem Docker
├── docker-compose.yml      # Orquestração do container
└── requirements.txt        # Dependências Python
```

## 👨‍💻 Autor

Desenvolvido por **Arthur Rodrigues**.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/arthurcrodri/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)](https://github.com/arthurcrodri)