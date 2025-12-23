from WORKOUT_API.contrib.models import BaseModel
from sqlalchemy import Integer, Nullable, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

class CategoriaModel(BaseModel):
    __tablename__ = "categorias"

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    atleta: Mapped["AtletaModel"] = relationship(back_populates="categoria")