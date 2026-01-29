[Português (pt-BR)](README.pt-br.md)

# Series API (FastAPI)

REST API for creating and managing TV series (CRUD).  
Academic project (Alura) focused on: FastAPI, routing with APIRouter, data validation with Pydantic, persistence with SQLAlchemy and SQLite.

## Features
- Series CRUD (create, list, get, partial update, delete)
- Input validation with Pydantic
- Automatic documentation (Swagger UI and ReDoc)

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite

## Documentation (Swagger/ReDoc)
After running the project:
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

## Validation rules (Pydantic)
- `titulo` and `genero`: minimum 2 characters
- `ano_lancamento`: >= 1900
- `temporadas`: > 0
- PATCH: send only the fields you want to update

## Run locally

### 1) Create and activate a virtual environment
Windows (PowerShell):
python -m venv .venv  
.venv\Scripts\Activate.ps1

Linux/macOS:
python3 -m venv .venv  
source .venv/bin/activate

### 2) Install dependencies
pip install -r requirements.txt

### 3) Start the server (development)
uvicorn app.main:app --reload

## Quick examples (curl)

### Create a series
curl -X POST "http://127.0.0.1:8000/series" ^
  -H "Content-Type: application/json" ^
  -d "{\"titulo\":\"Dark\",\"genero\":\"Drama\",\"ano_lancamento\":2017,\"temporadas\":3}"

### List series
curl "http://127.0.0.1:8000/series"

### Partial update (PATCH)
curl -X PATCH "http://127.0.0.1:8000/series/1" ^
  -H "Content-Type: application/json" ^
  -d "{\"temporadas\":4}"

## Project structure (summary)
- `app/main.py`: creates the FastAPI app and registers routers.
- `app/routers/`: routes (e.g., home and series).
- `app/schemas.py`: Pydantic schemas (request/response).
- `app/db/`: database connection and ORM models (SQLAlchemy).
- `app/dependencies.py`: FastAPI dependencies (e.g., `get_db` with `yield`).

## License
This project is licensed under the MIT License. See the `LICENSE` file.
