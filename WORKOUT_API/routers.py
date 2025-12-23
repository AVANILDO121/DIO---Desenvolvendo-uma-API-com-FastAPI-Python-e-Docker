from fastapi import APIRouter
from WORKOUT_API.atleta.controller import router as atleta
from WORKOUT_API.categoria.controller import router as categoria
from WORKOUT_API.centro_treinamento.controller import router as centro_treinamento

api_router = APIRouter()
api_router.include_router(atleta, prefix="/atletas", tags=["atletas"])
api_router.include_router(categoria, prefix="/categoria", tags=["categoria"])
api_router.include_router(centro_treinamento, prefix="/centros_treinamento", tags=["centros_treinamento"])
