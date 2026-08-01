from sqlmodel import SQLModel, Field

class HistorialArtefacto(SQLModel, table=True):
    __tablename__ = "historial_artefacto"
    id_historial_artefacto: int = Field(default=None, primary_key=True)
    id_artefacto: int = Field(foreign_key="artefacto.id_artefacto")
    fecha_cambio: str
    potencia_watts: float
    horas_uso_dia: float
    costo_kwh: float
