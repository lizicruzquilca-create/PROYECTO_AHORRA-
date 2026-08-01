import reflex as rx
from ..states import ReciboState
from ..components.navbar import navbar

COLOR_PRIMARY = "#2E7D32"
COLOR_BG = "#F5F5F5"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT_SECONDARY = "#616161"


def _nav_bar():
    return navbar("/escanear")


def _upload_zone():
    return rx.card(
        rx.vstack(
            rx.icon("cloud_upload", size=48, color=COLOR_PRIMARY),
            rx.text("Sube tu recibo de luz", font_size="1.1em", font_weight="600"),
            rx.text("PNG, JPG, BMP, TIFF o PDF", color=COLOR_TEXT_SECONDARY, font_size="0.85em"),
            rx.upload(
                rx.button(
                    rx.icon("upload", size=16),
                    "Seleccionar archivo",
                    background=COLOR_PRIMARY,
                    color="white",
                    padding="0.75em 2em",
                    border_radius="8px",
                    font_weight="600",
                    _hover={"opacity": 0.9},
                ),
                on_drop=ReciboState.manejar_upload,
                multiple=False,
                accept={
                    "image/png": [".png"],
                    "image/jpeg": [".jpg", ".jpeg"],
                    "image/bmp": [".bmp"],
                    "image/tiff": [".tiff", ".tif"],
                    "application/pdf": [".pdf"],
                },
                border="2px dashed #E0E0E0",
                border_radius="12px",
                padding="1em",
                _hover={"border_color": COLOR_PRIMARY},
            ),
            rx.text(
                "o captura una foto con la cámara",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.85em",
                margin_top="0.5em",
            ),
            rx.upload(
                rx.button(
                    rx.icon("camera", size=16),
                    "Usar cámara",
                    variant="outline",
                    border_color=COLOR_PRIMARY,
                    color=COLOR_PRIMARY,
                    padding="0.75em 2em",
                    border_radius="8px",
                    font_weight="600",
                ),
                on_drop=ReciboState.manejar_upload,
                multiple=False,
                accept={
                    "image/*": [],
                },
                id="camera-upload",
            ),
            rx.cond(
                ReciboState.procesando,
                rx.hstack(
                    rx.spinner(size="2", color=COLOR_PRIMARY),
                    rx.text("Procesando imagen...", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                    spacing="3",
                ),
            ),
            spacing="4",
            align="center",
            width="100%",
            padding="2em",
        ),
        background=COLOR_CARD,
        border_radius="12px",
        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
        width="100%",
    )


def _mensajes():
    return rx.vstack(
        rx.cond(
            ReciboState.error,
            rx.callout.root(
                rx.callout.icon(),
                rx.callout.text(ReciboState.error),
                color_scheme="red",
                width="100%",
            ),
        ),
        rx.cond(
            ReciboState.exito,
            rx.callout.root(
                rx.callout.icon(),
                rx.callout.text(ReciboState.exito),
                color_scheme="green",
                width="100%",
            ),
        ),
        spacing="3",
        width="100%",
    )


def _resultado_ocr():
    return rx.cond(
        ReciboState.archivo_cargado,
        rx.card(
            rx.vstack(
                rx.heading("Datos detectados", font_size="1.2em", color=COLOR_PRIMARY),
                rx.text(f"Archivo: {ReciboState.nombre_archivo}", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                rx.divider(width="100%"),
                rx.hstack(
                    rx.vstack(
                        rx.text("Consumo (kWh)", font_weight="600", color=COLOR_TEXT_SECONDARY),
                        rx.input(
                            value=ReciboState.consumo_detectado,
                            on_change=ReciboState.on_consumo_change,
                            width="8em",
                            padding="0.5em",
                            border="1px solid #E0E0E0",
                            border_radius="8px",
                        ),
                        align="center",
                        spacing="2",
                    ),
                    rx.vstack(
                        rx.text("Monto total (S/)", font_weight="600", color=COLOR_TEXT_SECONDARY),
                        rx.input(
                            value=ReciboState.monto_detectado,
                            on_change=ReciboState.on_monto_change,
                            width="8em",
                            padding="0.5em",
                            border="1px solid #E0E0E0",
                            border_radius="8px",
                        ),
                        align="center",
                        spacing="2",
                    ),
                    spacing="8",
                    justify="center",
                    width="100%",
                ),
                rx.divider(width="100%"),
                rx.text("Texto extraído (OCR):", font_weight="600", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                rx.text_area(
                    value=ReciboState.texto_ocr,
                    on_change=ReciboState.on_texto_ocr_change,
                    width="100%",
                    min_height="120px",
                    padding="0.75em",
                    border="1px solid #E0E0E0",
                    border_radius="8px",
                    font_size="0.8em",
                ),
                _comparacion(),
                rx.hstack(
                    rx.button(
                        rx.icon("save", size=16),
                        "Guardar recibo",
                        on_click=ReciboState.guardar_recibo,
                        background=COLOR_PRIMARY,
                        color="white",
                        padding="0.75em 2em",
                        border_radius="8px",
                        font_weight="600",
                        _hover={"opacity": 0.9},
                    ),
                    rx.button(
                        rx.icon("refresh_cw", size=16),
                        "Reintentar",
                        on_click=ReciboState.reintentar,
                        variant="outline",
                        border_color=COLOR_TEXT_SECONDARY,
                        color=COLOR_TEXT_SECONDARY,
                        padding="0.75em 2em",
                        border_radius="8px",
                    ),
                    spacing="4",
                    width="100%",
                    justify="center",
                ),
                spacing="4",
                width="100%",
            ),
            padding="1.5em",
            background=COLOR_CARD,
            border_radius="12px",
            box_shadow="0 2px 8px rgba(0,0,0,0.08)",
            width="100%",
        ),
    )


def _comparacion():
    return rx.cond(
        ReciboState.comp_consumo_app != "",
        rx.card(
            rx.vstack(
                rx.heading("Comparación con artefactos", font_size="1.1em", color=COLOR_PRIMARY),
                rx.text("Consumo de energía", font_weight="600", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
                rx.hstack(
                    rx.vstack(
                        rx.text("App (estimado)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                        rx.text(ReciboState.comp_consumo_app, font_size="1.5em", font_weight="700", color=COLOR_PRIMARY),
                        rx.text("kWh/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                        align="center",
                        spacing="1",
                    ),
                    rx.vstack(
                        rx.text("vs", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                    ),
                    rx.vstack(
                        rx.text("Recibo (real)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                        rx.text(ReciboState.comp_consumo_recibo, font_size="1.5em", font_weight="700", color="#1565C0"),
                        rx.text("kWh/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                        align="center",
                        spacing="1",
                    ),
                    rx.vstack(
                        rx.text("Diferencia", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                        rx.text(ReciboState.comp_diferencia, font_size="1.5em", font_weight="700", color="#E65100"),
                        rx.text("kWh/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                        align="center",
                        spacing="1",
                    ),
                    spacing="6",
                    justify="center",
                    width="100%",
                ),
                rx.callout.root(
                    rx.callout.icon(),
                    rx.callout.text(f"Resultado energía: {ReciboState.comp_resultado}"),
                    color_scheme="blue",
                    width="100%",
                ),
                rx.cond(
                    ReciboState.comp_costo_recibo != "",
                    rx.vstack(
                        rx.divider(width="100%"),
                        rx.text("Costo en soles", font_weight="600", font_size="0.9em", color=COLOR_TEXT_SECONDARY),
                        rx.hstack(
                            rx.vstack(
                                rx.text("App (estimado)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                rx.text(f"S/ {ReciboState.comp_costo_app}", font_size="1.5em", font_weight="700", color=COLOR_PRIMARY),
                                rx.text("soles/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                                align="center",
                                spacing="1",
                            ),
                            rx.vstack(
                                rx.text("vs", color=COLOR_TEXT_SECONDARY, font_size="0.9em"),
                            ),
                            rx.vstack(
                                rx.text("Recibo (real)", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                rx.text(f"S/ {ReciboState.comp_costo_recibo}", font_size="1.5em", font_weight="700", color="#1565C0"),
                                rx.text("soles/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                                align="center",
                                spacing="1",
                            ),
                            rx.vstack(
                                rx.text("Diferencia", font_weight="600", font_size="0.85em", color=COLOR_TEXT_SECONDARY),
                                rx.text(f"S/ {ReciboState.comp_costo_diferencia}", font_size="1.5em", font_weight="700", color="#E65100"),
                                rx.text("soles/mes", font_size="0.8em", color=COLOR_TEXT_SECONDARY),
                                align="center",
                                spacing="1",
                            ),
                            spacing="6",
                            justify="center",
                            width="100%",
                        ),
                        rx.cond(
                            ReciboState.comp_costo_resultado.contains("mas"),
                            rx.callout.root(
                                rx.callout.icon(),
                                rx.callout.text(f"Resultado costo: {ReciboState.comp_costo_resultado}"),
                                color_scheme="red",
                                width="100%",
                            ),
                            rx.callout.root(
                                rx.callout.icon(),
                                rx.callout.text(f"Resultado costo: {ReciboState.comp_costo_resultado}"),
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
            padding="1em",
            background=COLOR_CARD,
            border_radius="12px",
            box_shadow="0 2px 4px rgba(0,0,0,0.06)",
            width="100%",
        ),
    )


def escanear_recibo_page():
    return rx.container(
        rx.vstack(
            _nav_bar(),
            rx.hstack(
                rx.icon("file_text", size=28, color=COLOR_PRIMARY),
                rx.heading("Escanear recibo de luz", font_size="1.5em", color=COLOR_PRIMARY),
                spacing="2",
                align="center",
            ),
            rx.text(
                "Sube una foto o PDF de tu recibo para extraer los datos automáticamente",
                color=COLOR_TEXT_SECONDARY,
                font_size="0.95em",
            ),
            rx.divider(width="100%"),
            _upload_zone(),
            _mensajes(),
            _resultado_ocr(),
            spacing="4",
            align="start",
            width="100%",
            padding="2em 0",
        ),
        max_width="700px",
        padding="1em",
        background=COLOR_BG,
        min_height="100vh",
    )
