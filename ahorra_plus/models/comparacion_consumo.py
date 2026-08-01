from sqlmodel import SQLModel, Field

class ComparacionConsumo(SQLModel, table=True):
    __tablename__ = "comparacion_consumo"
    id_comparacion: int = Field(default=None, primary_key=True)
    id_usuario: int = Field(foreign_key="usuario_hogar.id_usuario")
    id_consumo_mensual: int = Field(foreign_key="consumo_mensual.id_consumo_mensual")
    id_recibo: int = Field(foreign_key="recibo_luz.id_recibo")
    diferencia_kwh: float
    diferencia_soles: float
    resultado: str
