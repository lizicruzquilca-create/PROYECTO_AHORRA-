from sqlmodel import SQLModel, Field

class CategoriaArtefacto(SQLModel, table=True):
    __tablename__ = "categoria_artefacto"
    id_categoria: int = Field(default=None, primary_key=True)
    nombre_categoria: str
    descripcion: str
