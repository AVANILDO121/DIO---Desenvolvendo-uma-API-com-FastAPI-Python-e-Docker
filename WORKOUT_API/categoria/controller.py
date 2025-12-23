from uuid import uuid4
from fastapi import APIRouter, status, Body, HTTPException
from pydantic import UUID4
from WORKOUT_API.categoria.schemas import CategoriaIn, CategoriaOut
from WORKOUT_API.contrib.dependencies import DatabaseDependency
from WORKOUT_API.categoria.models import CategoriaModel
from sqlalchemy.future import select

router = APIRouter()

@router.post(path="/", summary="Criar uma nova categória",
             status_code=status.HTTP_201_CREATED,
             response_model=CategoriaOut,
             )

async def post(
    db_session: DatabaseDependency, 
    categoria_in: CategoriaIn = Body(...)
    ) -> CategoriaOut:
    
    categoria_out = CategoriaOut(id=uuid4(), **categoria_in.model_dump())
    categoria_model = CategoriaModel(**categoria_out.model_dump())

    db_session.add(categoria_model)
    await db_session.commit()

    return categoria_out

@router.get(path="/", summary="Consultar todas as Categorias",
             status_code=status.HTTP_200_OK,
             response_model=list[CategoriaOut],
             )

async def query(db_session: DatabaseDependency) -> list[CategoriaOut]:
    result = await db_session.execute(select(CategoriaModel))
    categorias: list[CategoriaOut] = result.scalars().all()
    
    return categorias

@router.get(path="/{id}", summary="Consultar uma Categorias pelo id",
             status_code=status.HTTP_200_OK,
             response_model=CategoriaOut,
             )

async def query(id: UUID4, db_session: DatabaseDependency) -> CategoriaOut:
    result = await db_session.execute(select(CategoriaModel).filter_by(id=id))
    categoria = result.scalars().first()
    
    if not categoria:
        raise HTTPException(
            status_code =status.HTTP_404_NOT_FOUND,
            detail=f"Categoria não encontrada no id : {id}"
        )
    return categoria