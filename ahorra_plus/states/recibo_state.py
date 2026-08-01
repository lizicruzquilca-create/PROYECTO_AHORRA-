import reflex as rx
from sqlmodel import select
from datetime import datetime
import asyncio
import re
from pathlib import Path
import tempfile
import os
from ..models import ReciboLuz, Artefacto, UsuarioHogar


def _convertir_pdf_a_imagenes(ruta_pdf: str) -> list[str]:
    try:
        import fitz
        doc = fitz.open(ruta_pdf)
        rutas = []
        zoom = 200 / 72
        mat = fitz.Matrix(zoom, zoom)
        for i, page in enumerate(doc):
            pix = page.get_pixmap(matrix=mat)
            ruta_tmp = os.path.join(tempfile.gettempdir(), f"recibo_pagina_{i}.png")
            pix.save(ruta_tmp)
            rutas.append(ruta_tmp)
        doc.close()
        return rutas
    except Exception:
        return []


def _extraer_datos_ocr(texto: str) -> dict:
    consumo = None
    monto = None
    for line in texto.split("\n"):
        m_kwh = re.search(r"(\d+[.,]?\d*)\s*kWh", line, re.IGNORECASE)
        if m_kwh:
            val = m_kwh.group(1).replace(",", ".")
            try:
                consumo = float(val)
            except ValueError:
                pass
        m_monto = re.search(
            r"(?:total\s*a\s*pagar|monto\s*total|importe\s*total|total)[^\d]*(\d+[.,]\d+)",
            line, re.IGNORECASE,
        )
        if m_monto:
            val = m_monto.group(1).replace(",", ".")
            try:
                monto = float(val)
            except ValueError:
                pass
        if monto is None:
            m_monto2 = re.search(r"S/\s*(\d+[.,]\d+)", line)
            if m_monto2:
                val = m_monto2.group(1).replace(",", ".")
                try:
                    monto = float(val)
                except ValueError:
                    pass
    return {"consumo_kwh": consumo, "monto_total": monto}


def _ejecutar_ocr(rutas_imagenes: list[str]) -> str:
    import easyocr
    reader = easyocr.Reader(["es"], gpu=False)
    textos = []
    for ruta_img in rutas_imagenes:
        resultado = reader.readtext(ruta_img, detail=0)
        textos.extend(resultado)
    return "\n".join(textos)


def _calcular_consumo_app() -> float:
    with rx.session() as session:
        usuario = session.exec(select(UsuarioHogar).limit(1)).first()
        if not usuario:
            return 0.0
        artefactos = session.exec(
            select(Artefacto).where(Artefacto.id_usuario == usuario.id_usuario)
        ).all()
    return sum((a.potencia_watts / 1000) * a.horas_uso_dia * 30 for a in artefactos)


def _calcular_costo_app() -> float:
    with rx.session() as session:
        usuario = session.exec(select(UsuarioHogar).limit(1)).first()
        if not usuario:
            return 0.0
        artefactos = session.exec(
            select(Artefacto).where(Artefacto.id_usuario == usuario.id_usuario)
        ).all()
    return sum(((a.potencia_watts / 1000) * a.horas_uso_dia * 30) * a.costo_kwh for a in artefactos)


class ReciboState(rx.State):
    archivo_cargado: bool = False
    nombre_archivo: str = ""
    texto_ocr: str = ""
    consumo_detectado: str = ""
    monto_detectado: str = ""
    error: str = ""
    exito: str = ""
    procesando: bool = False
    guardado: bool = False
    id_recibo_guardado: int | None = None
    comp_consumo_app: str = ""
    comp_consumo_recibo: str = ""
    comp_diferencia: str = ""
    comp_resultado: str = ""
    comp_costo_app: str = ""
    comp_costo_recibo: str = ""
    comp_costo_diferencia: str = ""
    comp_costo_resultado: str = ""

    def limpiar_mensajes(self):
        self.error = ""
        self.exito = ""

    async def manejar_upload(self, files: list[rx.UploadFile]):
        self.limpiar_mensajes()
        self.procesando = True
        self.guardado = False
        self.comp_consumo_app = ""
        self.comp_consumo_recibo = ""
        self.comp_diferencia = ""
        self.comp_resultado = ""
        self.comp_costo_app = ""
        self.comp_costo_recibo = ""
        self.comp_costo_diferencia = ""
        self.comp_costo_resultado = ""

        if not files:
            self.error = "No se seleccionó ningún archivo."
            self.procesando = False
            return

        archivo = files[0]
        self.nombre_archivo = archivo.filename or "archivo"
        extension = Path(self.nombre_archivo).suffix.lower()

        if extension not in (".png", ".jpg", ".jpeg", ".pdf", ".bmp", ".tiff", ".tif"):
            self.error = "Formato no soportado. Usa PNG, JPG, BMP, TIFF o PDF."
            self.procesando = False
            return

        copia_dir = os.path.join(tempfile.gettempdir(), "ahorra_uploads")
        os.makedirs(copia_dir, exist_ok=True)
        ruta_copia = os.path.join(copia_dir, self.nombre_archivo)

        try:
            data = await archivo.read()
            with open(ruta_copia, "wb") as f:
                f.write(data)
        except Exception as e:
            self.error = f"Error al leer el archivo: {str(e)}"
            self.procesando = False
            return

        rutas_imagenes = []

        if extension == ".pdf":
            rutas_imagenes = _convertir_pdf_a_imagenes(ruta_copia)
            if not rutas_imagenes:
                self.error = "No se pudo leer el PDF. Instala pymupdf: pip install pymupdf"
                self.procesando = False
                return
        else:
            rutas_imagenes = [ruta_copia]

        try:
            self.texto_ocr = await asyncio.to_thread(_ejecutar_ocr, rutas_imagenes)
        except ImportError:
            self.error = "EasyOCR no está instalado. Ejecuta: pip install easyocr"
            self.procesando = False
            return
        except Exception as e:
            self.error = f"Error al procesar OCR: {str(e)}"
            self.procesando = False
            return
        finally:
            for ruta_tmp in rutas_imagenes:
                if Path(ruta_tmp).exists():
                    try:
                        os.remove(ruta_tmp)
                    except OSError:
                        pass
            if Path(ruta_copia).exists():
                try:
                    os.remove(ruta_copia)
                except OSError:
                    pass

        if not self.texto_ocr.strip():
            self.error = "No se pudo leer texto del archivo. Intenta con una imagen más clara o un PDF de mejor calidad."
            self.procesando = False
            return

        datos = _extraer_datos_ocr(self.texto_ocr)
        self.consumo_detectado = f"{datos['consumo_kwh']:.1f}" if datos["consumo_kwh"] is not None else ""
        self.monto_detectado = f"{datos['monto_total']:.2f}" if datos["monto_total"] is not None else ""
        self.archivo_cargado = True
        self.procesando = False
        self._comparar_con_app()

    def _parse_float(self, val: str) -> float | None:
        if not val or not val.strip():
            return None
        try:
            return float(val.replace(",", "."))
        except ValueError:
            return None

    def _comparar_con_app(self):
        consumo_recibo = self._parse_float(self.consumo_detectado)
        costo_recibo = self._parse_float(self.monto_detectado)
        if consumo_recibo is None:
            return
        consumo_app = _calcular_consumo_app()
        costo_app = _calcular_costo_app()
        self.comp_consumo_app = f"{consumo_app:.1f}"
        self.comp_consumo_recibo = f"{consumo_recibo:.1f}"
        dif = consumo_app - consumo_recibo
        self.comp_diferencia = f"{abs(dif):.1f}"
        if abs(dif) < 10:
            self.comp_resultado = "Similar"
        elif dif > 0:
            self.comp_resultado = "Mayor (estimado > recibo)"
        else:
            self.comp_resultado = "Menor (estimado < recibo)"
        self.comp_costo_app = f"{costo_app:.2f}"
        self.comp_costo_recibo = f"{costo_recibo:.2f}" if costo_recibo is not None else ""
        if costo_recibo is not None:
            dif_costo = costo_app - costo_recibo
            self.comp_costo_diferencia = f"{abs(dif_costo):.2f}"
            if abs(dif_costo) < 5:
                self.comp_costo_resultado = "Similar"
            elif dif_costo > 0:
                self.comp_costo_resultado = "Pagando de menos (estimado > recibo)"
            else:
                self.comp_costo_resultado = "Pagando de mas (recibo > estimado)"

    def guardar_recibo(self):
        self.limpiar_mensajes()
        consumo = self._parse_float(self.consumo_detectado)
        monto = self._parse_float(self.monto_detectado)
        if consumo is None:
            self.error = "No se detectó el consumo. Corrige manualmente o vuelve a intentar."
            return
        try:
            with rx.session() as session:
                usuario = session.exec(select(UsuarioHogar).limit(1)).first()
                if not usuario:
                    self.error = "No hay usuario registrado."
                    return
                recibo = ReciboLuz(
                    id_usuario=usuario.id_usuario,
                    fecha_carga=datetime.now().isoformat(),
                    archivo_recibo=self.nombre_archivo,
                    texto_ocr=self.texto_ocr,
                    consumo_leido_kwh=consumo,
                    monto_total=monto if monto is not None else 0.0,
                    tipo_archivo=Path(self.nombre_archivo).suffix.lower(),
                )
                session.add(recibo)
                session.commit()
                session.refresh(recibo)
                self.id_recibo_guardado = recibo.id_recibo
                self.guardado = True
                self.exito = f"Recibo guardado. Consumo: {consumo:.1f} kWh"
        except Exception as e:
            self.error = f"Error al guardar: {str(e)}"

    def on_consumo_change(self, value: str):
        self.consumo_detectado = value
        self._comparar_con_app()

    def on_monto_change(self, value: str):
        self.monto_detectado = value

    def on_texto_ocr_change(self, value: str):
        self.texto_ocr = value

    def reiniciar(self):
        self.archivo_cargado = False
        self.nombre_archivo = ""
        self.texto_ocr = ""
        self.consumo_detectado = ""
        self.monto_detectado = ""
        self.error = ""
        self.exito = ""
        self.procesando = False
        self.guardado = False
        self.id_recibo_guardado = None
        self.comp_consumo_app = ""
        self.comp_consumo_recibo = ""
        self.comp_diferencia = ""
        self.comp_resultado = ""
        self.comp_costo_app = ""
        self.comp_costo_recibo = ""
        self.comp_costo_diferencia = ""
        self.comp_costo_resultado = ""

    def reintentar(self):
        self.reiniciar()

    @rx.var
    def recibo_guardado_id(self) -> int | None:
        return self.id_recibo_guardado
