import reflex as rx
from sqlmodel import select
from ..models import Artefacto, CategoriaArtefacto, UsuarioHogar


def _obtener_usuario(session):
    return session.exec(select(UsuarioHogar).limit(1)).first()


def _generar_recomendaciones(artefactos, session):
    filas = []

    if not artefactos:
        filas.append(["#1565C0", "Registra tus artefactos", "Agrega tus artefactos electricos para recibir recomendaciones personalizadas de ahorro."])
        return filas

    lista = []
    for a in artefactos:
        kwh = (a.potencia_watts / 1000) * a.horas_uso_dia * 30
        cat = session.exec(
            select(CategoriaArtefacto).where(
                CategoriaArtefacto.id_categoria == a.id_categoria
            )
        ).first()
        lista.append({"artefacto": a, "kwh": kwh, "categoria": cat.nombre_categoria if cat else ""})
    lista.sort(key=lambda x: x["kwh"], reverse=True)

    mayor = lista[0]
    nombre_mayor = mayor["artefacto"].nombre
    kwh_mayor = mayor["kwh"]

    filas.append(["#E65100", f"Mayor consumo: {nombre_mayor}", f"Este artefacto consume {kwh_mayor:.1f} kWh/mes. Considera reducir su tiempo de uso o reemplazarlo por uno mas eficiente."])

    for item in lista:
        a = item["artefacto"]
        if a.horas_uso_dia > 8:
            filas.append(["#1565C0", f"{a.nombre}: uso excesivo", f"Usas {a.nombre} {a.horas_uso_dia:.0f} horas/dia. Reducir 1 hora ahorraria {((a.potencia_watts / 1000) * 30):.1f} kWh/mes."])

    for item in lista:
        a = item["artefacto"]
        if a.potencia_watts >= 1500:
            filas.append(["#E65100", f"{a.nombre}: alta potencia ({a.potencia_watts:.0f}W)", "Aparatos con mas de 1500W generan alto consumo. Verifica si esta en modo standby cuando no se usa."])

    tiene_iluminacion = any("iluminacion" in i["categoria"].lower() or "foco" in i["artefacto"].nombre.lower() for i in lista)
    if tiene_iluminacion:
        filas.append(["#F9A825", "Cambia a focos LED", "Los focos LED consumen hasta 80% menos que los halogenos. Es una de las formas mas faciles de ahorrar."])
    else:
        filas.append(["#F9A825", "Usa iluminacion LED", "Si aun no usas focos LED, cambialos. Consumen hasta 80% menos energia que los focos tradicionales."])

    filas.append(["#E65100", "Evita el modo standby", "Los aparatos en standby consumen entre 5-10% de su consumo normal. Desconectalos cuando no los uses."])

    return filas


class RecomendacionState(rx.State):
    filas: list[list[str]] = []
    hay_datos: bool = False

    def cargar_recomendaciones(self):
        with rx.session() as session:
            usuario = _obtener_usuario(session)
            if not usuario:
                self.hay_datos = False
                return

            artefactos = session.exec(
                select(Artefacto).where(Artefacto.id_usuario == usuario.id_usuario)
            ).all()

            self.filas = _generar_recomendaciones(artefactos, session)
            self.hay_datos = len(artefactos) > 0
