from uuid import uuid4
from fastapi import APIRouter, status, Body, HTTPException
from pydantic import UUID4
from WORKOUT_API.centro_treinamento.schemas import CentroTreinamentoIn, CentroTreinamentoOut
from WORKOUT_API.contrib.dependencies import DatabaseDependency
from WORKOUT_API.centro_treinamento.models import CentroTreinamentoModel
from sqlalchemy.future import select

router = APIRouter()

@router.post(path="/", summary="Criar um novo centro de treinamento",
             status_code=status.HTTP_201_CREATED,
             response_model=CentroTreinamentoOut,
             )

async def post(
    db_session: DatabaseDependency, 
    centro_treinamento_in: CentroTreinamentoIn = Body(...)
    ) -> CentroTreinamentoOut:
    centro_treinamento_out = CentroTreinamentoOut(id=uuid4(), **centro_treinamento_in.model_dump())
    centro_treinamento_model = CentroTreinamentoModel(**centro_treinamento_out.model_dump())

    db_session.add(centro_treinamento_model)
    await db_session.commit()

    return centro_treinamento_out

@router.get(path="/", summary="Consultar todos os centros de treinamento",
             status_code=status.HTTP_200_OK,
             response_model=list[CentroTreinamentoOut],
             )

async def query(db_session: DatabaseDependency) -> list[CentroTreinamentoOut]:
    result = await db_session.execute(select(CentroTreinamentoModel))
    centros_treinamento_out: list[CentroTreinamentoOut] = result.scalars().all()
    
    return centros_treinamento_out

@router.get(path="/{id}", summary="Consultar um centro de treinamento pelo id",
             status_code=status.HTTP_200_OK,
             response_model=CentroTreinamentoOut,
             )

async def query(id: UUID4, db_session: DatabaseDependency) -> CentroTreinamentoOut:
    result = await db_session.execute(select(CentroTreinamentoModel).filter_by(id=id))
    centro_treinamento_out = result.scalars().first()
    
    if not centro_treinamento_out:
        raise HTTPException(
            status_code =status.HTTP_404_NOT_FOUND,
            detail=f"Centro de treinamento não encontrada no id : {id}"
        )
    return centro_treinamento_out