import reflex as rx
from ..states.mayor_consumo_state import MayorConsumoState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#616161"


def _nav_bar():
    return navbar("/mayor-consumo")


def _fila_artefacto(fila):
    return rx.hstack(
        rx.vstack(
            rx.text(fila[0], font_weight="600"),
            rx.text(fila[1], font_size="0.8em", color=COLOR_TEXT_SECONDARY),
            align="start",
            spacing="1",
        ),
        rx.spacer(),
        rx.vstack(
            rx.text(f"{fila[2]} kWh", font_weight="600", color=COLOR_PRIMARY),
            rx.text(f"S/ {fila[3]}", font_size="0.85em", color="#E65100"),
            align="end",
            spacing="1",
        ),
        width="100%",
        padding="0.75em 0",
        border_bottom="1px solid #F0F0F0",
    )


def mayor_consumo_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("chart_no_axes_column_increasing", size=28, color=COLOR_PRIMARY),
                rx.heading("Artefacto de mayor consumo", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text(
                "Identifica que artefacto consume mas energia en tu hogar",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.95em",
            ),
            rx.divider(width="100%"),
            rx.cond(
                MayorConsumoState.hay_datos,
                rx.vstack(
                    rx.card(
                        rx.vstack(
                            rx.text("Mayor consumo detectado", font_size="1em", font_weight="600", color="#E65100"),
                            rx.heading(MayorConsumoState.mayor_nombre, font_size="1.8em", font_weight="700", color=COLOR_PRIMARY),
                            rx.text(f"Categoria: {MayorConsumoState.mayor_categoria}", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                            rx.divider(width="100%"),
                            rx.hstack(
                                rx.vstack(
                                    rx.text("Consumo", font_weight="600", color=COLOR_TEXT_SECONDARY),
                                    rx.text(MayorConsumoState.mayor_kwh, font_size="2em", font_weight="700", color=COLOR_PRIMARY),
                                    rx.text("kWh/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                                    align="center",
                                    spacing="1",
                                ),
                                rx.vstack(
                                    rx.text("Costo", font_weight="600", color=COLOR_TEXT_SECONDARY),
                                    rx.text(f"S/ {MayorConsumoState.mayor_soles}", font_size="2em", font_weight="700", color="#E65100"),
                                    rx.text("soles/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                                    align="center",
                                    spacing="1",
                                ),
                                rx.vstack(
                                    rx.text("Del total", font_weight="600", color=COLOR_TEXT_SECONDARY),
                                    rx.text(f"{MayorConsumoState.porcentaje}%", font_size="2em", font_weight="700", color="#1565C0"),
                                    rx.text(f"de {MayorConsumoState.total_kwh} kWh", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                                    align="center",
                                    spacing="1",
                                ),
                                spacing="6",
                                justify="center",
                                width="100%",
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        padding="1.5em",
                        background=COLOR_CARD,
                        border_radius="12px",
                        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
                        width="100%",
                    ),
                    rx.card(
                        rx.vstack(
                            rx.heading("Todos los artefactos", font_size="1.1em", font_weight="600", color=COLOR_PRIMARY),
                            rx.text("Ordenados de mayor a menor consumo", color=COLOR_TEXT_SECONDARY, font_size="0.85em"),
                            rx.divider(width="100%"),
                            rx.foreach(
                                MayorConsumoState.filas,
                                _fila_artefacto,
                            ),
                            spacing="2",
                            width="100%",
                        ),
                        padding="1.5em",
                        background=COLOR_CARD,
                        border_radius="12px",
                        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
                        width="100%",
                    ),
                    spacing="4",
                    width="100%",
                ),
                rx.card(
                    rx.vstack(
                        rx.icon("circle_alert", size=48, color=COLOR_TEXT_SECONDARY),
                        rx.text("Sin datos", font_size="1.1em", font_weight="600", color=COLOR_TEXT_SECONDARY),
                        rx.text("Registra tus artefactos para identificar cual consume mas.", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                        rx.link(
                            rx.button("Registrar artefactos", background=COLOR_PRIMARY, color="white"),
                            href="/",
                        ),
                        spacing="3",
                        align="center",
                    ),
                    padding="2em",
                    background=COLOR_CARD,
                    border_radius="12px",
                    box_shadow="0 2px 8px rgba(0,0,0,0.08)",
                    width="100%",
                ),
            ),
            spacing="4",
            align="start",
            width="100%",
            padding="2em 0",
        ),
        max_width="600px",
        padding="1em",
        background=COLOR_BG,
        min_height="100vh",
    )
