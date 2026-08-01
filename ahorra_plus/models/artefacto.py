from sqlmodel import SQLModel, Field

class Artefacto(SQLModel, table=True):
    __tablename__ = "artefacto"
    id_artefacto: int = Field(default=None, primary_key=True)
    id_usuario: int = Field(foreign_key="usuario_hogar.id_usuario")
    id_categoria: int = Field(foreign_key="categoria_artefacto.id_categoria")
    nombre: str
    potencia_watts: float
    horas_uso_dia: float
    costo_kwh: float
    estado: str
