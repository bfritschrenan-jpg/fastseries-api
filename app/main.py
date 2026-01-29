from fastapi import FastAPI
from app.routers.series_routes import router as series_router
from app.routers.home_routes import router as home_router

app = FastAPI(
    title="API de Séries",
    description="CRUD de séries com FastAPI + SQLAlchemy + SQLite.",
    version="1.0.0",
)
app.include_router(series_router)
app.include_router(home_router)