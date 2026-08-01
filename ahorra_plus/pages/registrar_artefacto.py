import reflex as rx
from ..states import ArtefactoState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT = "#212121"
COLOR_TEXT_SECONDARY = "#616161"

def _campo(label: str, placeholder: str, on_change, valor: str, tipo: str = "text"):
    return rx.vstack(
        rx.text(label, font_weight="600", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
        rx.input(
            placeholder=placeholder,
            on_change=on_change,
            value=valor,
            type=tipo,
            width="100%",
            padding="0.75em",
            border="1px solid #E0E0E0",
            border_radius="8px",
            _focus={"border_color": COLOR_PRIMARY, "outline": "none"},
        ),
        width="100%",
        spacing="1",
        align="start",
    )

def _select_categoria():
    return rx.vstack(
        rx.text("Categoría", font_weight="600", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
        rx.select(
            ArtefactoState.categoria_nombres,
            placeholder="Selecciona una categoría",
            on_change=ArtefactoState.on_categoria_change,
            value=ArtefactoState.form_categoria,
            width="100%",
        ),
        width="100%",
        spacing="1",
        align="start",
    )

def _formulario():
    return rx.card(
        rx.vstack(
            rx.heading(
                rx.cond(
                    ArtefactoState.editando_id,
                    "Editar artefacto",
                    "Registrar artefacto",
                ),
                font_size="1.3em",
                color=COLOR_PRIMARY,
            ),
            rx.cond(
                ArtefactoState.error,
                rx.callout.root(
                    rx.callout.icon(),
                    rx.callout.text(ArtefactoState.error),
                    color_scheme="red",
                    width="100%",
                ),
            ),
            rx.cond(
                ArtefactoState.exito,
                rx.callout.root(
                    rx.callout.icon(),
                    rx.callout.text(ArtefactoState.exito),
                    color_scheme="green",
                    width="100%",
                ),
            ),
            _campo("Nombre del artefacto", "Ej: Refrigeradora", ArtefactoState.on_nombre_change, ArtefactoState.form_nombre),
            _campo("Potencia (watts)", "Ej: 350", ArtefactoState.on_potencia_change, ArtefactoState.form_potencia, "number"),
            _campo("Horas de uso por día", "Ej: 8", ArtefactoState.on_horas_change, ArtefactoState.form_horas, "number"),
            _campo("Costo por kWh (S/)", "Ej: 0.65", ArtefactoState.on_costo_change, ArtefactoState.form_costo, "number"),
            _select_categoria(),
            rx.hstack(
                rx.button(
                    rx.cond(ArtefactoState.editando_id, "Actualizar", "Guardar"),
                    on_click=ArtefactoState.guardar,
                    background=COLOR_PRIMARY,
                    color="white",
                    padding="0.75em 2em",
                    border_radius="8px",
                    font_weight="600",
                    _hover={"opacity": 0.9},
                ),
                rx.cond(
                    ArtefactoState.editando_id,
                    rx.button(
                        "Cancelar",
                        on_click=ArtefactoState.cancelar_edicion,
                        variant="outline",
                        border_color=COLOR_TEXT_SECONDARY,
                        color=COLOR_TEXT_SECONDARY,
                        padding="0.75em 2em",
                        border_radius="8px",
                    ),
                ),
                spacing="4",
            ),
            width="100%",
            spacing="4",
        ),
        padding="1.5em",
        background=COLOR_CARD,
        border_radius="12px",
        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
        width="100%",
    )

def _calcular_consumo(a):
    kwh_mes = (a.potencia_watts / 1000) * a.horas_uso_dia * 30
    return f"{kwh_mes:.2f} kWh"

def _calcular_costo(a):
    kwh_mes = (a.potencia_watts / 1000) * a.horas_uso_dia * 30
    costo_mes = kwh_mes * a.costo_kwh
    return f"S/ {costo_mes:.2f}"

def _tabla_artefactos():
    return rx.cond(
        ArtefactoState.artefactos.length() > 0,
        rx.card(
            rx.vstack(
                rx.heading("Mis artefactos", font_size="1.3em", color=COLOR_PRIMARY),
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Nombre"),
                            rx.table.column_header_cell("Potencia (W)"),
                            rx.table.column_header_cell("Horas/día"),
                            rx.table.column_header_cell("Costo kWh"),
                            rx.table.column_header_cell("kWh/mes"),
                            rx.table.column_header_cell("Costo S//mes"),
                            rx.table.column_header_cell("Acciones"),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            ArtefactoState.artefactos,
                            lambda a: rx.table.row(
                                rx.table.row_header_cell(a.nombre),
                                rx.table.cell(f"{a.potencia_watts:.0f} W"),
                                rx.table.cell(f"{a.horas_uso_dia:.1f} h"),
                                rx.table.cell(f"S/ {a.costo_kwh:.3f}"),
                                rx.table.cell(_calcular_consumo(a)),
                                rx.table.cell(_calcular_costo(a)),
                                rx.table.cell(
                                    rx.hstack(
                                        rx.icon_button(
                                            rx.icon("pencil"),
                                            on_click=lambda: ArtefactoState.editar(a.id_artefacto),
                                            size="1",
                                            color_scheme="blue",
                                            variant="ghost",
                                        ),
                                        rx.icon_button(
                                            rx.icon("trash-2"),
                                            on_click=lambda: ArtefactoState.eliminar(a.id_artefacto),
                                            size="1",
                                            color_scheme="red",
                                            variant="ghost",
                                        ),
                                        spacing="1",
                                    ),
                                ),
                            ),
                        ),
                    ),
                    width="100%",
                ),
                width="100%",
                spacing="4",
            ),
            padding="1.5em",
            background=COLOR_CARD,
            border_radius="12px",
            box_shadow="0 2px 8px rgba(0,0,0,0.08)",
            width="100%",
        ),
        rx.card(
            rx.vstack(
                rx.icon("lightbulb", size=48, color=COLOR_TEXT_SECONDARY),
                rx.text("Aún no has registrado ningún artefacto.", color=COLOR_TEXT_SECONDARY),
                rx.text("Completa el formulario de arriba para empezar.", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                spacing="4",
                align="center",
                width="100%",
                padding="2em",
            ),
            background=COLOR_CARD,
            border_radius="12px",
            box_shadow="0 2px 8px rgba(0,0,0,0.08)",
            width="100%",
        ),
    )

def _nav_bar():
    return navbar("/")

def registrar_artefacto_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("zap", size=28, color=COLOR_PRIMARY),
                rx.heading("Ahorra+", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text("Controla el consumo de tus artefactos eléctricos", color=COLOR_TEXT_SECONDARY, font_size="0.95em"),
            rx.divider(width="100%"),
            _formulario(),
            _tabla_artefactos(),
            spacing="4",
            align="start",
            width="100%",
            padding="2em 0",
        ),
        max_width="800px",
        padding="1em",
        background=COLOR_BG,
        min_height="100vh",
    )
