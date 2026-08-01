import reflex as rx
from sqlmodel import select
from ..models import Artefacto, CategoriaArtefacto, UsuarioHogar

class ArtefactoState(rx.State):
    form_nombre: str = ""
    form_potencia: str = ""
    form_horas: str = ""
    form_costo: str = ""
    form_categoria: str = ""
    editando_id: int | None = None
    error: str = ""
    exito: str = ""

    @rx.var
    def categorias(self) -> list[CategoriaArtefacto]:
        with rx.session() as session:
            return session.exec(
                select(CategoriaArtefacto).order_by(CategoriaArtefacto.nombre_categoria)
            ).all()

    @rx.var
    def categoria_nombres(self) -> list[str]:
        with rx.session() as session:
            cats = session.exec(
                select(CategoriaArtefacto).order_by(CategoriaArtefacto.nombre_categoria)
            ).all()
            return [c.nombre_categoria for c in cats]

    @rx.var
    def artefactos(self) -> list[Artefacto]:
        with rx.session() as session:
            usuario = self._obtener_usuario(session)
            if not usuario:
                return []
            return session.exec(
                select(Artefacto).where(Artefacto.id_usuario == usuario.id_usuario)
            ).all()

    def _obtener_usuario(self, session):
        return session.exec(select(UsuarioHogar).limit(1)).first()

    def limpiar_mensajes(self):
        self.error = ""
        self.exito = ""

    def on_nombre_change(self, value: str):
        self.form_nombre = value

    def on_potencia_change(self, value: str):
        self.form_potencia = value

    def on_horas_change(self, value: str):
        self.form_horas = value

    def on_costo_change(self, value: str):
        self.form_costo = value

    def on_categoria_change(self, value: str):
        self.form_categoria = value

    def guardar(self):
        self.limpiar_mensajes()
        if not self.form_nombre.strip():
            self.error = "El nombre del artefacto es obligatorio."
            return
        if not self.form_potencia.strip():
            self.error = "La potencia en watts es obligatoria."
            return
        if not self.form_horas.strip():
            self.error = "Las horas de uso por día son obligatorias."
            return
        if not self.form_costo.strip():
            self.error = "El costo por kWh es obligatorio."
            return
        if not self.form_categoria:
            self.error = "Selecciona una categoría."
            return
        try:
            potencia = float(self.form_potencia)
            horas = float(self.form_horas)
            costo = float(self.form_costo)
        except ValueError:
            self.error = "Los valores numéricos deben ser válidos."
            return
        if potencia <= 0 or horas <= 0 or costo <= 0:
            self.error = "Los valores deben ser mayores a cero."
            return
        with rx.session() as session:
            usuario = self._obtener_usuario(session)
            categoria = session.exec(
                select(CategoriaArtefacto).where(
                    CategoriaArtefacto.nombre_categoria == self.form_categoria
                )
            ).first()
            if not categoria:
                self.error = "Categoría no válida."
                return
            if self.editando_id:
                artefacto = session.exec(
                    select(Artefacto).where(Artefacto.id_artefacto == self.editando_id)
                ).first()
                if artefacto:
                    artefacto.nombre = self.form_nombre.strip()
                    artefacto.potencia_watts = potencia
                    artefacto.horas_uso_dia = horas
                    artefacto.costo_kwh = costo
                    artefacto.id_categoria = categoria.id_categoria
                    session.add(artefacto)
                    session.commit()
                    self.exito = f"'{artefacto.nombre}' actualizado correctamente."
            else:
                artefacto = Artefacto(
                    id_usuario=usuario.id_usuario,
                    id_categoria=categoria.id_categoria,
                    nombre=self.form_nombre.strip(),
                    potencia_watts=potencia,
                    horas_uso_dia=horas,
                    costo_kwh=costo,
                    estado="activo",
                )
                session.add(artefacto)
                session.commit()
                session.refresh(artefacto)
                self.exito = f"'{artefacto.nombre}' registrado correctamente."
        self.reset_form()

    def reset_form(self):
        self.form_nombre = ""
        self.form_potencia = ""
        self.form_horas = ""
        self.form_costo = ""
        self.form_categoria = ""
        self.editando_id = None

    def editar(self, artefacto_id: int):
        with rx.session() as session:
            artefacto = session.exec(
                select(Artefacto).where(Artefacto.id_artefacto == artefacto_id)
            ).first()
            if artefacto:
                self.form_nombre = artefacto.nombre
                self.form_potencia = str(artefacto.potencia_watts)
                self.form_horas = str(artefacto.horas_uso_dia)
                self.form_costo = str(artefacto.costo_kwh)
                categoria = session.exec(
                    select(CategoriaArtefacto).where(
                        CategoriaArtefacto.id_categoria == artefacto.id_categoria
                    )
                ).first()
                self.form_categoria = categoria.nombre_categoria if categoria else ""
                self.editando_id = artefacto.id_artefacto

    def cancelar_edicion(self):
        self.reset_form()

    def eliminar(self, artefacto_id: int):
        with rx.session() as session:
            artefacto = session.exec(
                select(Artefacto).where(Artefacto.id_artefacto == artefacto_id)
            ).first()
            if artefacto:
                nombre = artefacto.nombre
                session.delete(artefacto)
                session.commit()
                self.exito = f"'{nombre}' eliminado correctamente."
