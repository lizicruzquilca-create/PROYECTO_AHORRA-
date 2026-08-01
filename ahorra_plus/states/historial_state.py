import reflex as rx
from sqlmodel import select
from datetime import datetime
from ..models import ConsumoMensual, UsuarioHogar


MESES_ES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]


def _obtener_usuario(session):
    return session.exec(select(UsuarioHogar).limit(1)).first()


class HistorialState(rx.State):
    filas: list[list[str]] = []
    hay_datos: bool = False

    def cargar_historial(self):
        with rx.session() as session:
            usuario = _obtener_usuario(session)
            if not usuario:
                self.hay_datos = False
                return

            registros = session.exec(
                select(ConsumoMensual)
                .where(ConsumoMensual.id_usuario == usuario.id_usuario)
                .order_by(ConsumoMensual.anio.desc(), ConsumoMensual.mes.desc())
            ).all()

            if not registros:
                self.hay_datos = False
                return

            filas_l = []
            for i, r in enumerate(registros):
                anterior = registros[i + 1] if i + 1 < len(registros) else None
                if anterior:
                    diff = r.consumo_total_kwh - anterior.consumo_total_kwh
                    diff_pct = (diff / anterior.consumo_total_kwh * 100) if anterior.consumo_total_kwh > 0 else 0
                    if abs(diff) < 1:
                        diffTexto = "Sin cambio"
                        color = "#1565C0"
                    elif diff > 0:
                        diffTexto = f"+{diff:.1f} kWh"
                        color = "#E53935"
                    else:
                        diffTexto = f"{diff:.1f} kWh"
                        color = "#43A047"
                else:
                    diffTexto = "Primer registro"
                    color = "#616161"

                filas_l.append([
                    f"{MESES_ES[r.mes]} {r.anio}",
                    f"{r.consumo_total_kwh:.1f}",
                    f"{r.monto_estimado:.2f}",
                    diffTexto,
                    color,
                ])

            self.filas = filas_l
            self.hay_datos = True
