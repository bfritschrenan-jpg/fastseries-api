from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base


class SerieModel(Base):
    __tablename__ = "series"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column()
    genero: Mapped[str] = mapped_column()
    ano_lancamento: Mapped[int] = mapped_column()
    temporadas: Mapped[int] = mapped_column()