from sqlmodel import SQLModel, Field

class ReciboLuz(SQLModel, table=True):
    __tablename__ = "recibo_luz"
    id_recibo: int = Field(default=None, primary_key=True)
    id_usuario: int = Field(foreign_key="usuario_hogar.id_usuario")
    fecha_carga: str
    archivo_recibo: str
    texto_ocr: str
    consumo_leido_kwh: float
    monto_total: float
    tipo_archivo: str
