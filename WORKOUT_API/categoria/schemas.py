from typing import Annotated

from pydantic import Field, UUID4
from WORKOUT_API.contrib.schemas import BaseSchema

class CategoriaIn(BaseSchema):
    nome: Annotated[str, Field(description="Nome da Categoria", example="Scale", max_length=10)]


class CategoriaOut(CategoriaIn):
    id: Annotated[UUID4, Field(description="Identificador de categoria")]

