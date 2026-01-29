from fastapi import APIRouter

router = APIRouter(tags=["Home"])

@router.get("/")
def home():
   return {"mensagem": "Catálogo de Séries em construção"}