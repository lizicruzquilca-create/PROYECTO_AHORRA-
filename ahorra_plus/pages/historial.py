import reflex as rx
from ..states.historial_state import HistorialState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#616161"


def _nav_bar():
    return navbar("/historial")


def _tarjeta_historial(fila):
    return rx.card(
        rx.vstack(
            rx.hstack(
                rx.text(fila[0], font_weight="600", font_size="1.05em"),
                rx.spacer(),
                rx.text(fila[3], font_size="0.85em", font_weight="500", color=fila[4]),
                width="100%",
                justify="between",
            ),
            rx.divider(width="100%"),
            rx.hstack(
                rx.vstack(
                    rx.text("Consumo", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                    rx.text(f"{fila[1]} kWh", font_weight="700", font_size="1.2em", color=COLOR_PRIMARY),
                    align="center",
                    spacing="1",
                ),
                rx.vstack(
                    rx.text("Costo", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                    rx.text(f"S/ {fila[2]}", font_weight="700", font_size="1.2em", color="#E65100"),
                    align="center",
                    spacing="1",
                ),
                spacing="8",
                justify="center",
                width="100%",
            ),
            spacing="3",
            width="100%",
        ),
        padding="1.2em",
        background=COLOR_CARD,
        border_radius="12px",
        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
        width="100%",
    )


def historial_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("chart_no_axes_column_increasing", size=28, color=COLOR_PRIMARY),
                rx.heading("Historial mensual", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text(
                "Evolucion de tu consumo electrico mes a mes",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.95em",
            ),
            rx.divider(width="100%"),
            rx.cond(
                HistorialState.hay_datos,
                rx.foreach(
                    HistorialState.filas,
                    _tarjeta_historial,
                ),
                rx.card(
                    rx.vstack(
                        rx.icon("circle_alert", size=48, color=COLOR_TEXT_SECONDARY),
                        rx.text("Sin historial", font_size="1.1em", font_weight="600", color=COLOR_TEXT_SECONDARY),
                        rx.text("El historial se genera automaticamente al registrar tu consumo mensual.", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                        rx.link(
                            rx.button("Ver consumo mensual", background=COLOR_PRIMARY, color="white"),
                            href="/consumo",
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
