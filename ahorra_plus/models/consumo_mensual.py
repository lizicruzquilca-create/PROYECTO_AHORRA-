from sqlmodel import SQLModel, Field

class ConsumoMensual(SQLModel, table=True):
    __tablename__ = "consumo_mensual"
    id_consumo_mensual: int = Field(default=None, primary_key=True)
    id_usuario: int = Field(foreign_key="usuario_hogar.id_usuario")
    mes: int
    anio: int
    consumo_total_kwh: float
    monto_estimado: float
