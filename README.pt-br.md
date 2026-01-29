[English](README.md)

# API de Séries (FastAPI)

API REST para cadastro e gerenciamento de séries (CRUD).  
Projeto de estudo (Alura) com foco em: FastAPI, rotas com APIRouter, validação com Pydantic, persistência com SQLAlchemy e SQLite.

## Features
- CRUD de séries (criar, listar, buscar, atualizar parcialmente, remover)
- Validação de entrada com Pydantic
- Documentação automática (Swagger UI e ReDoc)

## Tecnologias
- Python
- FastAPI
- SQLAlchemy
- SQLite

## Documentação (Swagger/ReDoc)
Após rodar o projeto:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints
- GET `/` (home)
- POST `/series`
- GET `/series`
- GET `/series/id/{serie_id}`
- GET `/series/titulo/{serie_titulo}`
- PATCH `/series/{serie_id}`
- DELETE `/series/{serie_id}`

## Regras de validação (Pydantic)
- `titulo` e `genero`: mínimo 2 caracteres
- `ano_lancamento`: >= 1900
- `temporadas`: > 0
- PATCH: envie apenas os campos que deseja alterar

## Como rodar localmente

### 1) Criar e ativar ambiente virtual
Windows (PowerShell):
python -m venv .venv  
.venv\Scripts\Activate.ps1

Linux/macOS:
python3 -m venv .venv  
source .venv/bin/activate

### 2) Instalar dependências
pip install -r requirements.txt

### 3) Subir o servidor (desenvolvimento)
uvicorn app.main:app --reload

## Exemplos rápidos (curl)

### Criar série
curl -X POST "http://127.0.0.1:8000/series" ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\":\"Dark\",\"genero\":\"Drama\",\"ano_lancamento\":2017,\"temporadas\":3}"

### Listar séries
curl "http://127.0.0.1:8000/series"

### Atualizar parcialmente (PATCH)
curl -X PATCH "http://127.0.0.1:8000/series/1" ^
  -H "Content-Type: application/json" ^
  -d "{\"temporadas\":4}"

## Estrutura do projeto (resumo)
- `app/main.py`: cria a aplicação FastAPI e registra os routers.
- `app/routers/`: rotas (ex.: home e séries).
- `app/schemas.py`: schemas Pydantic (request/response).
- `app/db/`: conexão e modelos ORM (SQLAlchemy).
- `app/dependencies.py`: dependências do FastAPI (ex.: `get_db` com `yield`).

## Licença
Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE`. [page:139]
