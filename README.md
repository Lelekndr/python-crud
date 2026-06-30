# 📝 Python CRUD — FastAPI + PostgreSQL

API REST para gerenciamento de tarefas, construída com FastAPI, SQLAlchemy assíncrono e PostgreSQL via Docker.

## 🚀 Tecnologias

- **Python 3.14**
- **FastAPI** — framework web assíncrono
- **SQLAlchemy (async)** — ORM com suporte a asyncio
- **asyncpg** — driver assíncrono para PostgreSQL
- **Pydantic v2** — validação de dados e settings
- **PostgreSQL 16** — banco de dados (via Docker)
- **Docker Compose** — ambiente de desenvolvimento

## 📋 Funcionalidades

- ✅ Criar tarefa
- ✅ Listar todas as tarefas
- ✅ Buscar tarefa por ID
- ✅ Atualizar tarefa (parcial)
- ✅ Deletar tarefa

## 🗄️ Modelo de Dados

| Campo | Tipo | Descrição |
|---|---|---|
| id | UUID v7 | Identificador único gerado automaticamente |
| title | String(250) | Título da tarefa |
| description | Text | Descrição opcional |
| completed | Boolean | Status de conclusão (padrão: false) |
| created_at | DateTime | Data de criação |
| updated_at | DateTime | Data de atualização |

## 🔌 Endpoints

| Método | Rota | Descrição |
|---|---|---|
| POST | `/tasks` | Criar tarefa |
| GET | `/tasks` | Listar todas as tarefas |
| GET | `/tasks/{task_id}` | Buscar tarefa por ID |
| PUT | `/tasks/{task_id}` | Atualizar tarefa |
| DELETE | `/tasks/{task_id}` | Deletar tarefa |

## 📁 Estrutura do Projeto

```
python-crud/
├── app/
│   ├── __init__.py
│   ├── main.py          # Instância do FastAPI, lifespan, rotas
│   ├── config.py        # Settings via pydantic-settings
│   ├── database.py      # Engine, sessão e init do banco
│   ├── models.py        # Model SQLAlchemy (Task)
│   ├── schemas.py       # Schemas Pydantic (TaskCreate, TaskRead, UpdateTasks)
│   └── crud.py          # Funções de acesso ao banco
├── .env
├── .gitignore
├── docker-compose.yml
└── requirements.txt
```

## ⚙️ Como rodar localmente

### Pré-requisitos

- Python 3.11+
- Docker e Docker Compose

### 1. Clone o repositório

```bash
git clone https://github.com/Lelekndr/python-crud.git
cd python-crud
```

### 2. Crie o ambiente virtual e instale as dependências

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/macOS

pip install -r requirements.txt
```

### 3. Configure o `.env`

Crie um arquivo `.env` na raiz do projeto:

```env
POSTGRES_USER=todo_user
POSTGRES_PASSWORD=todo_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5433
POSTGRES_DB=todo_db
DB_ECHO=False
```

### 4. Suba o banco com Docker

```bash
docker compose up -d
```

Aguarde o container ficar `healthy`:

```bash
docker ps
```

### 5. Suba a API

```bash
uvicorn app.main:app --reload
```

A API estará disponível em `http://localhost:8000`.

## 📖 Documentação interativa

O FastAPI gera automaticamente uma interface Swagger em:

```
http://localhost:8000/docs
```

## 📦 Exemplos de uso

### Criar tarefa

```http
POST /tasks
Content-Type: application/json

{
  "title": "Estudar FastAPI",
  "description": "Terminar o CRUD com SQLAlchemy assíncrono"
}
```

### Atualizar tarefa

```http
PUT /tasks/{task_id}
Content-Type: application/json

{
  "completed": true
}
```

## 👤 Autor

Feito por [Lelekndr](https://github.com/Lelekndr)