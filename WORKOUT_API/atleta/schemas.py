from datetime import datetime
from typing import Annotated, Optional
from pydantic import UUID4, BaseModel, ConfigDict, Field, PositiveFloat, field_validator
from WORKOUT_API.categoria.schemas import CategoriaIn
from WORKOUT_API.centro_treinamento.schemas import CentroTreinamentoAtleta
from WORKOUT_API.contrib.schemas import BaseSchema, OutMixin

class Atleta(BaseSchema):
    nome: Annotated[str, Field(description="Nome do atleta", example="João", max_length= 50)]
    cpf: Annotated[str, Field(description="CPF do atleta", example="12648765003", max_length=11)] 
    idade: Annotated[int, Field(description="Idade do atleta", example=23)]
    peso: Annotated[PositiveFloat, Field(description="Peso do atleta", example= 83.9)]
    altura: Annotated[PositiveFloat, Field(description="Altura do atleta", example= 1.67)]
    sexo: Annotated[str, Field(description="Sexo do atleta", example="M", max_length=1)]
    categoria: Annotated[CategoriaIn, Field(description="Categria do atleta")]
    centro_treinamento: Annotated[CentroTreinamentoAtleta, Field(description="Centro de treinamento do atleta")]

class AtletaIn(Atleta):
    pass

class AtletaOut(Atleta, OutMixin):
    id: UUID4
    created_at: datetime
    
    @field_validator('cpf', mode='before')
    @classmethod
    def coerce_cpf_to_str(cls, v):
        return str(v) if v is not None else v

    model_config = ConfigDict(from_attributes=True)

class AtletaUpdate(BaseSchema):
    nome: Annotated[Optional[str], Field(None, description="Nome do atleta", example="João", max_length=50)]
    idade: Annotated[Optional[int], Field(None, description="Idade do atleta", example=25)]