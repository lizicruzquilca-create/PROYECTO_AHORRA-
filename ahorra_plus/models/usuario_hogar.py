from sqlmodel import SQLModel, Field

class UsuarioHogar(SQLModel, table=True):
    __tablename__ = "usuario_hogar"
    id_usuario: int = Field(default=None, primary_key=True)
    nombres: str
    apellidos: str
    correo: str
    password_hash: str
    fecha_creacion: str
