import reflex as rx
from sqlmodel import select
from ..models import Artefacto, CategoriaArtefacto, UsuarioHogar


def _obtener_usuario(session):
    return session.exec(select(UsuarioHogar).limit(1)).first()


class MayorConsumoState(rx.State):
    mayor_nombre: str = ""
    mayor_kwh: str = ""
    mayor_soles: str = ""
    mayor_categoria: str = ""
    total_kwh: str = ""
    porcentaje: str = ""
    hay_datos: bool = False
    filas: list[list[str]] = []

    def cargar_datos(self):
        with rx.session() as session:
            usuario = _obtener_usuario(session)
            if not usuario:
                self.hay_datos = False
                return

            artefactos = session.exec(
                select(Artefacto).where(Artefacto.id_usuario == usuario.id_usuario)
            ).all()

            if not artefactos:
                self.hay_datos = False
                return

            lista = []
            total_kwh = 0.0
            for a in artefactos:
                kwh = (a.potencia_watts / 1000) * a.horas_uso_dia * 30
                soles = kwh * a.costo_kwh
                total_kwh += kwh

                cat = session.exec(
                    select(CategoriaArtefacto).where(
                        CategoriaArtefacto.id_categoria == a.id_categoria
                    )
                ).first()

                lista.append({
                    "nombre": a.nombre,
                    "kwh": kwh,
                    "soles": soles,
                    "categoria": cat.nombre_categoria if cat else "Sin categoria",
                })

            lista.sort(key=lambda x: x["kwh"], reverse=True)

            self.filas = [
                [x["nombre"], x["categoria"], f"{x['kwh']:.1f}", f"{x['soles']:.2f}"]
                for x in lista
            ]

            mayor = lista[0]
            self.mayor_nombre = mayor["nombre"]
            self.mayor_kwh = f"{mayor['kwh']:.1f}"
            self.mayor_soles = f"{mayor['soles']:.2f}"
            self.mayor_categoria = mayor["categoria"]
            self.total_kwh = f"{total_kwh:.1f}"

            if total_kwh > 0:
                self.porcentaje = f"{(mayor['kwh'] / total_kwh * 100):.1f}"
            else:
                self.porcentaje = "0"

            self.hay_datos = True
