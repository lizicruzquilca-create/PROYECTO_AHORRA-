from sqlmodel import SQLModel, Field

class ConsumoArtefacto(SQLModel, table=True):
    __tablename__ = "consumo_artefacto"
    id_consumo_artefacto: int = Field(default=None, primary_key=True)
    id_consumo_mensual: int = Field(foreign_key="consumo_mensual.id_consumo_mensual")
    id_artefacto: int = Field(foreign_key="artefacto.id_artefacto")
    consumo_kwh: float
    monto_estimado: float
