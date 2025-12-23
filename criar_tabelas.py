import asyncio

from WORKOUT_API.configs.database import engine
from WORKOUT_API.contrib.models import BaseModel 
from WORKOUT_API.atleta.models import AtletaModel
from WORKOUT_API.categoria.models import CategoriaModel
from WORKOUT_API.centro_treinamento.models import CentroTreinamentoModel

async def create_db():
    print("Iniciando a criação das tabelas...")
    async with engine.begin() as conn:
        # O run_sync é necessário para operações de DDL (como criar tabelas) em motores assíncronos
        await conn.run_sync(BaseModel.metadata.create_all)
    print("✅ Tabelas criadas com sucesso no seu banco SQLite!")

if __name__ == "__main__":
    try:
        asyncio.run(create_db())
    except Exception as e:
        print(f"❌ Erro ao criar tabelas: {e}")