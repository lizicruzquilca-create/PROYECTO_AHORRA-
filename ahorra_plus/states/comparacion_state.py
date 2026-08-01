import reflex as rx
from sqlmodel import select
from datetime import datetime
from ..models import Artefacto, ReciboLuz, ComparacionConsumo, ConsumoMensual, UsuarioHogar


MESES_ES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]


def _obtener_usuario(session):
    return session.exec(select(UsuarioHogar).limit(1)).first()


class ComparacionState(rx.State):
    consumo_app: str = ""
    consumo_recibo: str = ""
    diferencia: str = ""
    resultado: str = ""
    costo_app: str = ""
    costo_recibo: str = ""
    costo_diferencia: str = ""
    costo_resultado: str = ""
    explicacion: str = ""
    tiene_datos: bool = False
    tiene_previas: bool = False
    filas_previas: list[list[str]] = []

    def cargar_comparacion(self):
        with rx.session() as session:
            usuario = _obtener_usuario(session)
            if not usuario:
                self.tiene_datos = False
                return

            artefactos = session.exec(
                select(Artefacto).where(Artefacto.id_usuario == usuario.id_usuario)
            ).all()

            consumo_app_val = sum(
                (a.potencia_watts / 1000) * a.horas_uso_dia * 30 for a in artefactos
            )
            costo_app_val = sum(
                ((a.potencia_watts / 1000) * a.horas_uso_dia * 30) * a.costo_kwh for a in artefactos
            )

            recibo = session.exec(
                select(ReciboLuz)
                .where(ReciboLuz.id_usuario == usuario.id_usuario)
                .order_by(ReciboLuz.id_recibo.desc())
                .limit(1)
            ).first()

            if not recibo:
                self.consumo_app = f"{consumo_app_val:.1f}"
                self.consumo_recibo = ""
                self.diferencia = ""
                self.resultado = "Sin recibo registrado"
                self.costo_app = f"{costo_app_val:.2f}"
                self.costo_recibo = ""
                self.costo_diferencia = ""
                self.costo_resultado = ""
                self.explicacion = "Escanea un recibo de luz para comparar con el consumo estimado por la app."
                self.tiene_datos = False
                self._cargar_previas(session, usuario.id_usuario)
                return

            consumo_recibo_val = recibo.consumo_leido_kwh
            costo_recibo_val = recibo.monto_total
            dif = consumo_app_val - consumo_recibo_val
            abs_dif = abs(dif)

            self.consumo_app = f"{consumo_app_val:.1f}"
            self.consumo_recibo = f"{consumo_recibo_val:.1f}"
            self.diferencia = f"{abs_dif:.1f}"

            self.costo_app = f"{costo_app_val:.2f}"
            self.costo_recibo = f"{costo_recibo_val:.2f}"
            dif_costo = costo_app_val - costo_recibo_val
            self.costo_diferencia = f"{abs(dif_costo):.2f}"

            if abs_dif < 10:
                self.resultado = "Similar"
                self.explicacion = (
                    f"El consumo estimado ({consumo_app_val:.1f} kWh) es similar al real "
                    f"({consumo_recibo_val:.1f} kWh). Tus calculos son bastante precisos."
                )
            elif dif > 0:
                self.resultado = "Mayor estimado"
                self.explicacion = (
                    f"La app estima {consumo_app_val:.1f} kWh pero el recibo dice {consumo_recibo_val:.1f} kWh. "
                    f"Es posible que algunos artefactos no se usen tanto como se calculo."
                )
            else:
                self.resultado = "Mayor real"
                self.explicacion = (
                    f"El recibo muestra {consumo_recibo_val:.1f} kWh pero la app estima {consumo_app_val:.1f} kWh. "
                    f"Puede haber artefactos no registrados o consumos adicionales."
                )

            if abs(dif_costo) < 5:
                self.costo_resultado = "Similar"
            elif dif_costo > 0:
                self.costo_resultado = "Pagando de menos (estimado > recibo)"
            else:
                self.costo_resultado = "Pagando de mas (recibo > estimado)"

            now = datetime.now()
            consumo_mensual = session.exec(
                select(ConsumoMensual).where(
                    ConsumoMensual.id_usuario == usuario.id_usuario,
                    ConsumoMensual.mes == now.month,
                    ConsumoMensual.anio == now.year,
                )
            ).first()

            if consumo_mensual:
                existe = session.exec(
                    select(ComparacionConsumo).where(
                        ComparacionConsumo.id_consumo_mensual == consumo_mensual.id_consumo_mensual,
                        ComparacionConsumo.id_recibo == recibo.id_recibo,
                    )
                ).first()

                if not existe:
                    costo_kwh = artefactos[0].costo_kwh if artefactos else 0
                    comp = ComparacionConsumo(
                        id_usuario=usuario.id_usuario,
                        id_consumo_mensual=consumo_mensual.id_consumo_mensual,
                        id_recibo=recibo.id_recibo,
                        diferencia_kwh=dif,
                        diferencia_soles=dif * costo_kwh,
                        resultado=self.resultado,
                    )
                    session.add(comp)
                    session.commit()

            self.tiene_datos = True
            self._cargar_previas(session, usuario.id_usuario)

    def _cargar_previas(self, session, id_usuario):
        comparaciones = session.exec(
            select(ComparacionConsumo)
            .where(ComparacionConsumo.id_usuario == id_usuario)
            .order_by(ComparacionConsumo.id_comparacion.desc())
            .limit(6)
        ).all()

        filas = []
        for c in comparaciones:
            cm = session.exec(
                select(ConsumoMensual).where(
                    ConsumoMensual.id_consumo_mensual == c.id_consumo_mensual
                )
            ).first()
            mes_label = f"{MESES_ES[cm.mes]} {cm.anio}" if cm else "Mes desconocido"
            filas.append([mes_label, f"{c.diferencia_kwh:.1f}", c.resultado])

        self.filas_previas = filas
        self.tiene_previas = len(filas) > 0
