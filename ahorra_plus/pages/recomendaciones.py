import reflex as rx
from ..states.recomendacion_state import RecomendacionState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#616161"


def _nav_bar():
    return navbar("/recomendaciones")


def _tarjeta_recomendacion(fila):
    return rx.card(
        rx.hstack(
            rx.box(
                background=fila[0],
                width="48px",
                height="48px",
                min_width="48px",
                border_radius="10px",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.vstack(
                rx.text(fila[1], font_weight="600", font_size="1em"),
                rx.text(fila[2], color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                spacing="1",
                align="start",
                width="100%",
            ),
            spacing="3",
            align="start",
            width="100%",
        ),
        padding="1.2em",
        background=COLOR_CARD,
        border_radius="12px",
        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
        width="100%",
    )


def recomendaciones_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("lamp", size=28, color=COLOR_PRIMARY),
                rx.heading("Recomendaciones de ahorro", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text(
                "Consejos personalizados para reducir tu consumo electrico",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.95em",
            ),
            rx.divider(width="100%"),
            rx.cond(
                RecomendacionState.hay_datos,
                rx.foreach(
                    RecomendacionState.filas,
                    _tarjeta_recomendacion,
                ),
                rx.card(
                    rx.vstack(
                        rx.icon("circle_alert", size=48, color=COLOR_TEXT_SECONDARY),
                        rx.text("Sin recomendaciones", font_size="1.1em", font_weight="600", color=COLOR_TEXT_SECONDARY),
                        rx.text("Registra tus artefactos para recibir consejos personalizados.", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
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
