from rxconfig import config
import reflex as rx
from sqlmodel import select

from .models import (
    UsuarioHogar,
    CategoriaArtefacto,
    Artefacto,
    HistorialArtefacto,
    ConsumoMensual,
    ConsumoArtefacto,
    ReciboLuz,
    ComparacionConsumo,
    Recomendacion,
)
from .pages import (
    registrar_artefacto_page,
    escanear_recibo_page,
    consumo_page,
    mayor_consumo_page,
    recomendaciones_page,
    historial_page,
    comparacion_page,
)
from .states import (
    ArtefactoState,
    ReciboState,
    ConsumoState,
    MayorConsumoState,
    RecomendacionState,
    HistorialState,
    ComparacionState,
)

app = rx.App()

def seed_data():
    with rx.session() as session:
        if not session.exec(select(CategoriaArtefacto).limit(1)).first():
            categorias = [
                CategoriaArtefacto(nombre_categoria="Iluminacion", descripcion="Focos, lamparas, etc."),
                CategoriaArtefacto(nombre_categoria="Electrodomesticos", descripcion="Refrigeradora, lavadora, etc."),
                CategoriaArtefacto(nombre_categoria="Climatizacion", descripcion="Aire acondicionado, ventilador, etc."),
                CategoriaArtefacto(nombre_categoria="Electronica", descripcion="TV, computadora, etc."),
                CategoriaArtefacto(nombre_categoria="Cocina", descripcion="Microondas, horno, etc."),
                CategoriaArtefacto(nombre_categoria="Otros", descripcion="Otros artefactos"),
            ]
            for cat in categorias:
                session.add(cat)
        if not session.exec(select(UsuarioHogar).limit(1)).first():
            usuario = UsuarioHogar(
                nombres="Usuario",
                apellidos="Principal",
                correo="usuario@ahorraplus.com",
                password_hash="",
                fecha_creacion="",
            )
            session.add(usuario)
        session.commit()

seed_data()

app.add_page(
    registrar_artefacto_page,
    route="/",
    title="Ahorra+ - Registrar artefactos",
)

app.add_page(
    escanear_recibo_page,
    route="/escanear",
    title="Ahorra+ - Escanear recibo de luz",
    on_load=ReciboState.reiniciar,
)

app.add_page(
    consumo_page,
    route="/consumo",
    title="Ahorra+ - Consumo mensual",
    on_load=ConsumoState.cargar_resumen,
)

app.add_page(
    mayor_consumo_page,
    route="/mayor-consumo",
    title="Ahorra+ - Mayor consumo",
    on_load=MayorConsumoState.cargar_datos,
)

app.add_page(
    recomendaciones_page,
    route="/recomendaciones",
    title="Ahorra+ - Recomendaciones",
    on_load=RecomendacionState.cargar_recomendaciones,
)

app.add_page(
    historial_page,
    route="/historial",
    title="Ahorra+ - Historial mensual",
    on_load=HistorialState.cargar_historial,
)

app.add_page(
    comparacion_page,
    route="/comparar",
    title="Ahorra+ - Comparar con recibo",
    on_load=ComparacionState.cargar_comparacion,
)
