import reflex as rx
from ..states.comparacion_state import ComparacionState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#616161"


def _nav_bar():
    return navbar("/comparar")


def _fila_previa(fila):
    return rx.hstack(
        rx.text(fila[0], font_weight="500"),
        rx.spacer(),
        rx.text(f"Dif: {fila[1]} kWh", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
        rx.badge(fila[2], color_scheme="blue"),
        width="100%",
        padding="0.5em 0",
        border_bottom="1px solid #F0F0F0",
    )


def comparacion_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("git_compare", size=28, color=COLOR_PRIMARY),
                rx.heading("Comparar con recibo", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text(
                "Compara el consumo estimado por la app con el real de tu recibo",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.95em",
            ),
            rx.divider(width="100%"),
            rx.card(
                rx.vstack(
                    rx.heading("Consumo estimado vs Recibo real", font_size="1.1em", font_weight="600", color=COLOR_PRIMARY),
                    rx.divider(width="100%"),
                    rx.text("Energía", font_weight="600", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
                    rx.hstack(
                        rx.vstack(
                            rx.text("App (estimado)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                            rx.cond(
                                ComparacionState.consumo_app != "",
                                rx.text(f"{ComparacionState.consumo_app} kWh", font_size="1.5em", font_weight="700", color=COLOR_PRIMARY),
                                rx.text("--", font_size="1.5em", font_weight="700", color=COLOR_TEXT_SECONDARY),
                            ),
                            align="center",
                            spacing="1",
                        ),
                        rx.vstack(
                            rx.text("vs", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                        ),
                        rx.vstack(
                            rx.text("Recibo (real)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                            rx.cond(
                                ComparacionState.consumo_recibo != "",
                                rx.text(f"{ComparacionState.consumo_recibo} kWh", font_size="1.5em", font_weight="700", color="#1565C0"),
                                rx.text("--", font_size="1.5em", font_weight="700", color=COLOR_TEXT_SECONDARY),
                            ),
                            align="center",
                            spacing="1",
                        ),
                        rx.cond(
                            ComparacionState.diferencia != "",
                            rx.vstack(
                                rx.text("Diferencia", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                rx.text(f"{ComparacionState.diferencia} kWh", font_size="1.5em", font_weight="700", color="#E65100"),
                                align="center",
                                spacing="1",
                            ),
                        ),
                        spacing="6",
                        justify="center",
                        width="100%",
                    ),
                    rx.cond(
                        ComparacionState.resultado != "",
                        rx.callout.root(
                            rx.callout.icon(),
                            rx.callout.text(ComparacionState.resultado),
                            color_scheme="blue",
                            width="100%",
                        ),
                    ),
                    rx.cond(
                        ComparacionState.explicacion != "",
                        rx.text(ComparacionState.explicacion, color=COLOR_TEXT_SECONDARY, font_size="0.9em", width="100%"),
                    ),
                    rx.cond(
                        ComparacionState.costo_recibo != "",
                        rx.vstack(
                            rx.divider(width="100%"),
                            rx.text("Costo en soles", font_weight="600", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
                            rx.hstack(
                                rx.vstack(
                                    rx.text("App (estimado)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                    rx.text(f"S/ {ComparacionState.costo_app}", font_size="1.5em", font_weight="700", color=COLOR_PRIMARY),
                                    align="center",
                                    spacing="1",
                                ),
                                rx.vstack(
                                    rx.text("vs", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                                ),
                                rx.vstack(
                                    rx.text("Recibo (real)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                    rx.text(f"S/ {ComparacionState.costo_recibo}", font_size="1.5em", font_weight="700", color="#1565C0"),
                                    align="center",
                                    spacing="1",
                                ),
                                rx.vstack(
                                    rx.text("Diferencia", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                    rx.text(f"S/ {ComparacionState.costo_diferencia}", font_size="1.5em", font_weight="700", color="#E65100"),
                                    align="center",
                                    spacing="1",
                                ),
                                spacing="6",
                                justify="center",
                                width="100%",
                            ),
                            rx.cond(
                                ComparacionState.costo_resultado.contains("mas"),
                                rx.callout.root(
                                    rx.callout.icon(),
                                    rx.callout.text(ComparacionState.costo_resultado),
                                    color_scheme="red",
                                    width="100%",
                                ),
                                rx.callout.root(
                                    rx.callout.icon(),
                                    rx.callout.text(ComparacionState.costo_resultado),
                                    color_scheme="green",
                                    width="100%",
                                ),
                            ),
                            spacing="3",
                            width="100%",
                        ),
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
            rx.cond(
                ComparacionState.tiene_previas,
                rx.card(
                    rx.vstack(
                        rx.heading("Comparaciones anteriores", font_size="1.1em", font_weight="600", color=COLOR_PRIMARY),
                        rx.divider(width="100%"),
                        rx.foreach(
                            ComparacionState.filas_previas,
                            _fila_previa,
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
