import reflex as rx
from ..states.consumo_state import ConsumoState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#616161"


def _nav_bar():
    return navbar("/consumo")


def consumo_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("bar-chart-3", size=28, color=COLOR_PRIMARY),
                rx.heading("Consumo mensual total", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text(
                "Resumen del consumo estimado de tu hogar este mes",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.95em",
            ),
            rx.divider(width="100%"),
            rx.cond(
                ConsumoState.hay_datos,
                rx.vstack(
                    rx.card(
                        rx.vstack(
                            rx.text(ConsumoState.mes_nombre, font_size="1.1em", font_weight="600", color=COLOR_PRIMARY),
                            rx.divider(width="100%"),
                            rx.hstack(
                                rx.vstack(
                                    rx.text("Consumo total", font_weight="600", color=COLOR_TEXT_SECONDARY),
                                    rx.text(ConsumoState.total_kwh, font_size="2.5em", font_weight="700", color=COLOR_PRIMARY),
                                    rx.text("kWh/mes", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
                                    align="center",
                                    spacing="1",
                                ),
                                rx.vstack(
                                    rx.text("Costo estimado", font_weight="600", color=COLOR_TEXT_SECONDARY),
                                    rx.text(f"S/ {ConsumoState.total_soles}", font_size="2.5em", font_weight="700", color="#E65100"),
                                    rx.text("soles/mes", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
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
                        rx.text("Sin datos de consumo", font_size="1.1em", font_weight="600", color=COLOR_TEXT_SECONDARY),
                        rx.text("Registra tus artefactos eléctricos para ver el resumen de consumo.", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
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
