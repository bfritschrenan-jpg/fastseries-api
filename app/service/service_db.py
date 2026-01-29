from app.db.models.series_model import SerieModel
from sqlalchemy.orm import Session
from app.schemas import SerieCreate, SerieUpdate

def salvar_serie_db(db: Session, serie: SerieCreate):
    try:
        nova_serie = SerieModel(
            titulo=serie.titulo,
            genero=serie.genero,
            ano_lancamento=serie.ano_lancamento,
            temporadas=serie.temporadas,
        )
        db.add(nova_serie)
        db.commit()
        db.refresh(nova_serie)
        return nova_serie

    except Exception as e:
        db.rollback() 
        print(f"Erro ao salvar no banco: {e}")
        return False  
 
def buscar_series_db(db: Session):
    try:
        series = db.query(SerieModel).all()
        return series
    
    except Exception as e:
        print(f"Erro ao listar: {e}")
        return False 

def buscar_serie_por_id_db(db: Session, serie_id: int):
    try:
        serie = db.query(SerieModel).filter(SerieModel.id == serie_id).first()
        return serie
    
    except Exception as e:
        print(f"Erro ao buscar o série {serie_id}: {e}")
        return False
    
def buscar_serie_por_titulo_db(db: Session, serie_titulo: str): 
    try:
        serie = db.query(SerieModel).filter(SerieModel.titulo.ilike(f"%{serie_titulo}%")).all()
        return serie
    
    except Exception as e:
        print(f"Erro ao buscar o série {serie_titulo}: {e}")
        return False

def excluir_serie_db(db: Session, serie_id: int):
    try:
        serie = db.query(SerieModel).filter(SerieModel.id == serie_id).first()
        if serie:
            db.delete(serie)
            db.commit()
            return True
        return None
    
    except Exception as e:
        db.rollback()
        print(f"Erro ao deletar série {serie_id}: {e}")
        return False
    
def atualizar_serie_db(db, serie_id: int, dados_novos: SerieUpdate):
    try:
        serie_buscada = db.query(SerieModel).filter(SerieModel.id == serie_id).first()

        if not serie_buscada:
            return None
        dados_dict = dados_novos.model_dump(exclude_unset=True, exclude_none=True)

        for campo, valor in dados_dict.items():
            setattr(serie_buscada, campo, valor)

        db.commit()
        db.refresh(serie_buscada)
        return serie_buscada
    
    except Exception as e:
        db.rollback()
        print(f"Erro ao atualizar a serie de id {serie_id}: {e}")
        return False
    