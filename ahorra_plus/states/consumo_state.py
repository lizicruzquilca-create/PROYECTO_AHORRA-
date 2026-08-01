import reflex as rx
from sqlmodel import select
from datetime import datetime
from ..models import Artefacto, ConsumoMensual, ConsumoArtefacto, UsuarioHogar


def _obtener_usuario(session):
    return session.exec(select(UsuarioHogar).limit(1)).first()


class ConsumoState(rx.State):
    total_kwh: str = ""
    total_soles: str = ""
    mes_nombre: str = ""
    hay_datos: bool = False

    def cargar_resumen(self):
        now = datetime.now()
        mes = now.month
        anio = now.year
        meses_es = [
            "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
        ]
        self.mes_nombre = f"{meses_es[mes]} {anio}"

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

            total_kwh = 0.0
            total_soles = 0.0
            for a in artefactos:
                kwh_mes = (a.potencia_watts / 1000) * a.horas_uso_dia * 30
                total_kwh += kwh_mes
                total_soles += kwh_mes * a.costo_kwh

            self.total_kwh = f"{total_kwh:.1f}"
            self.total_soles = f"{total_soles:.2f}"
            self.hay_datos = True

            consumo = session.exec(
                select(ConsumoMensual).where(
                    ConsumoMensual.id_usuario == usuario.id_usuario,
                    ConsumoMensual.mes == mes,
                    ConsumoMensual.anio == anio,
                )
            ).first()

            if consumo:
                consumo.consumo_total_kwh = total_kwh
                consumo.monto_estimado = total_soles
            else:
                consumo = ConsumoMensual(
                    id_usuario=usuario.id_usuario,
                    mes=mes,
                    anio=anio,
                    consumo_total_kwh=total_kwh,
                    monto_estimado=total_soles,
                )
                session.add(consumo)

            session.commit()
