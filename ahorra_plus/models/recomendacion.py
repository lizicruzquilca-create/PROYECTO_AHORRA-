from sqlmodel import SQLModel, Field

class Recomendacion(SQLModel, table=True):
    __tablename__ = "recomendacion"
    id_recomendacion: int = Field(default=None, primary_key=True)
    id_usuario: int = Field(foreign_key="usuario_hogar.id_usuario")
    id_artefacto: int = Field(foreign_key="artefacto.id_artefacto")
    descripcion: str
    fecha_generacion: str
    tipo_recomendacion: str
