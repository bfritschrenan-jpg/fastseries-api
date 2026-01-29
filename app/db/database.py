from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

class Base(DeclarativeBase):
    pass

# --- CONEXÃO ---
engine = create_engine("sqlite:///data/meubanco.db")
SessionLocal = sessionmaker(bind=engine)