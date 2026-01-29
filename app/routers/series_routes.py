from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.service.service_db import salvar_serie_db, buscar_series_db, buscar_serie_por_id_db, buscar_serie_por_titulo_db, excluir_serie_db, atualizar_serie_db
from fastapi import HTTPException
from app.schemas import SerieCreate, SerieSchema, SerieUpdate
from app.dependencies import get_db

router = APIRouter(prefix="/series", tags=["Séries"])

@router.post("", response_model=SerieSchema, status_code=201)
def criar_series(serie: SerieCreate, db: Session = Depends(get_db)):
    resultado = salvar_serie_db(db=db, serie=serie)
    if resultado is False:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
    return resultado
        
@router.get("", response_model=list[SerieSchema], status_code=200)
def listar_series(db: Session = Depends(get_db)):
    resultado = buscar_series_db(db)
    if resultado is False:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
    return resultado

@router.get("/id/{serie_id}", response_model=SerieSchema, status_code=200)
def buscar_serie_id(serie_id: int, db: Session = Depends(get_db)):
    resultado = buscar_serie_por_id_db(db, serie_id=serie_id)
    if resultado is False:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
    if resultado is None:
        raise HTTPException(status_code=404, detail=f"Nenhuma série encontrada com o id: {serie_id}")

    return resultado

@router.get("/titulo/{serie_titulo}", response_model=list[SerieSchema], status_code=200)
def buscar_serie_titulo(serie_titulo: str, db: Session = Depends(get_db)):
    resultado = buscar_serie_por_titulo_db(db, serie_titulo=serie_titulo)
    if resultado is False:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
    if not resultado:
        raise HTTPException(status_code=404, detail=f"Nenhuma série encontrada com o título: {serie_titulo}")
    return resultado

@router.delete("/{serie_id}", status_code=204)
def deletar_serie(serie_id: int, db: Session = Depends(get_db)):
    resultado = excluir_serie_db(db, serie_id=serie_id)
    if resultado is False:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
    if not resultado:
        raise HTTPException(status_code=404, detail=f"Nenhuma série encontrada com o id: {serie_id}")
    return resultado

@router.patch("/{serie_id}", response_model=SerieSchema)
def editar_serie(serie_id: int, serie_dados: SerieUpdate, db: Session = Depends(get_db)):
    resultado = atualizar_serie_db(db, serie_id=serie_id, dados_novos=serie_dados)
    if resultado is False:
        raise HTTPException(status_code=500, detail="Erro interno no servidor")
    if resultado is None:
        raise HTTPException(status_code=404, detail=f"Nenhuma série encontrada com o id: {serie_id}")
    return resultado