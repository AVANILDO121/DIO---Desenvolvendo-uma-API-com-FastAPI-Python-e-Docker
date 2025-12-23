from datetime import datetime
from uuid import uuid4
from fastapi import APIRouter, HTTPException, status, Body
from pydantic import UUID4
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from WORKOUT_API.atleta.schemas import AtletaIn, AtletaOut, AtletaUpdate
from WORKOUT_API.categoria.models import CategoriaModel
from WORKOUT_API.centro_treinamento.models import CentroTreinamentoModel
from WORKOUT_API.contrib.dependencies import DatabaseDependency
from WORKOUT_API.atleta.models import AtletaModel

router = APIRouter()

@router.post(
    path="/", 
    summary="Criar um novo atleta",
    status_code=status.HTTP_201_CREATED,
    response_model=AtletaOut
)
async def post(
    db_session: DatabaseDependency, 
    atleta_in: AtletaIn = Body(...)
):
    categoria_nome = atleta_in.categoria.nome
    centro_treinamento_nome = atleta_in.centro_treinamento.nome

    # Busca Centro de Treinamento
    res_ct = await db_session.execute(
        select(CentroTreinamentoModel).filter_by(nome=centro_treinamento_nome)
    )
    centro_treinamento = res_ct.scalars().first()

    if not centro_treinamento:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"O centro de treinamento {centro_treinamento_nome} não foi encontrado."
        )

    # Busca Categoria
    res_cat = await db_session.execute(
        select(CategoriaModel).filter_by(nome=categoria_nome)
    )
    categoria = res_cat.scalars().first()

    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"A categoria {categoria_nome} não foi encontrada."
        )
    
    try:
        # Criação do Atleta
        atleta_model = AtletaModel(
            id=uuid4(),
            created_at=datetime.now(),
            **atleta_in.model_dump(exclude={'categoria', 'centro_treinamento'})
        )
        
        atleta_model.categoria_id = categoria.pk_id
        atleta_model.centro_treinamento_id = centro_treinamento.pk_id

        db_session.add(atleta_model)
        await db_session.commit()


        stmt = select(AtletaModel).filter_by(id=atleta_model.id).options(
            selectinload(AtletaModel.categoria),
            selectinload(AtletaModel.centro_treinamento)
        )
        
        result = await db_session.execute(stmt)
        atleta_response = result.scalars().first()

        return atleta_response

    except Exception as e:
        print(f"ERRO NO BANCO: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Ocorreu um erro ao inserir os dados no banco."
        )
    

@router.get(
    path="/", 
    summary="Consultar todos os atletas",
    status_code=status.HTTP_200_OK,
    response_model=list[AtletaOut]
)
async def query(db_session: DatabaseDependency):
    from sqlalchemy.orm import selectinload
    
    # Buscamos todos os atletas já trazendo as relações
    result = await db_session.execute(
        select(AtletaModel).options(
            selectinload(AtletaModel.categoria),
            selectinload(AtletaModel.centro_treinamento)
        )
    )
    atletas = result.scalars().all()

    # O model_validate com from_attributes=True resolve a conversão de tipos
    return atletas

@router.get(
        path="/{id}", summary="Consultar um atleta pelo id",
        status_code=status.HTTP_200_OK,
        response_model=AtletaOut,
)

async def query(id: UUID4, db_session: DatabaseDependency) -> AtletaOut:
    result = await db_session.execute(select(AtletaModel).filter_by(id=id))
    atleta_out = result.scalars().first()
    
    if not atleta_out:
        raise HTTPException(
            status_code =status.HTTP_404_NOT_FOUND,
            detail=f"Atleta não encontrada no id : {id}"
        )
    return atleta_out

@router.patch(
    path="/{id}", 
    summary="Editar um atleta id",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)
async def patch(id: UUID4, db_session: DatabaseDependency, atleta_up: AtletaUpdate = Body(...)) -> AtletaOut:
    result = await db_session.execute(select(AtletaModel).filter_by(id=id))
    atleta = result.scalars().first()
    
    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Atleta não encontrado no id: {id}"
        )

    atleta_update_data = atleta_up.model_dump(exclude_unset=True)

    for key, value in atleta_update_data.items():
        setattr(atleta, key, value)

    await db_session.commit()
    await db_session.refresh(atleta)
    return atleta

@router.delete(
    path="/{id}", 
    summary="Deletar um atleta",
    status_code=status.HTTP_204_NO_CONTENT
)
async def patch(id: UUID4, db_session: DatabaseDependency) -> None:
    result = await db_session.execute(select(AtletaModel).filter_by(id=id))
    del_atleta = result.scalars().first()
    
    if not del_atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Atleta não encontrado no id: {id}"
        )

    await db_session.delete(del_atleta)
    await db_session.commit()