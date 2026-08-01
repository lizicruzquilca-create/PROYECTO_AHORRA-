import reflex as rx

COLOR_PRIMARY = "#2E7D32"
COLOR_TEXT_SECONDARY = "#616161"


def _btn(ruta: str, icono: str, label: str, activo: bool):
    return rx.link(
        rx.button(
            rx.icon(icono, size=14),
            label,
            variant="ghost" if not activo else "solid",
            background=COLOR_PRIMARY if activo else "transparent",
            color="white" if activo else COLOR_TEXT_SECONDARY,
            font_weight="600" if activo else "400",
            font_size="0.75em",
            padding="0.4em 0.5em",
            height="2.2em",
        ),
        href=ruta,
    )


def navbar(ruta_activa: str = ""):
    return rx.hstack(
        _btn("/", "zap", "Artefactos", ruta_activa == "/"),
        _btn("/escanear", "file_text", "Recibo", ruta_activa == "/escanear"),
        _btn("/consumo", "bar_chart_3", "Consumo", ruta_activa == "/consumo"),
        _btn("/mayor-consumo", "chart_no_axes_column_increasing", "Mayor consumo", ruta_activa == "/mayor-consumo"),
        _btn("/comparar", "git_compare", "Comparar", ruta_activa == "/comparar"),
        _btn("/recomendaciones", "lamp", "Recomendaciones", ruta_activa == "/recomendaciones"),
        _btn("/historial", "history", "Historial", ruta_activa == "/historial"),
        width="100%",
        padding="0.5em 0",
        overflow_x="auto",
        flex_wrap="nowrap",
        spacing="1",
    )
