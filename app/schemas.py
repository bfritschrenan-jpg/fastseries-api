from pydantic import BaseModel, Field, field_validator, ValidationInfo
from typing import Optional

CODIGO_IGNORAR = "MANTER_ORIGINAL"

class SerieBase(BaseModel):
    titulo: str = Field(min_length=2)
    genero: str = Field(min_length=2)
    ano_lancamento: int = Field(ge=1900)
    temporadas: int = Field(gt=0)

    model_config = {"from_attributes": True}

class SerieCreate(SerieBase):
    pass

class SerieSchema(SerieBase):
    id: int | None = None

class SerieUpdate(BaseModel):
    titulo: Optional[str] = Field(CODIGO_IGNORAR, min_length=2)
    genero: Optional[str] = Field(CODIGO_IGNORAR, min_length=2)
    ano_lancamento: Optional[int] = Field(0)
    temporadas: Optional[int] = Field(0)

    @field_validator('titulo','genero')
    @classmethod
    def filtrar_codigo_seguranca(cls, valor_recebido):
        if valor_recebido == CODIGO_IGNORAR:
            return None
        return valor_recebido.strip() if valor_recebido else None
    
    @field_validator('ano_lancamento', 'temporadas')
    @classmethod
    def validador_numeros(cls, valor, info: ValidationInfo):
        if valor == 0: 
            return None
        if info.field_name == 'ano_lancamento' and valor < 1900:
            raise ValueError("Ano inválido")
        if info.field_name == 'temporadas' and valor < 1:
            raise ValueError("Mínimo 1 temporada")
        return valor