import reflex as rx

from .usuario_hogar import UsuarioHogar
from .categoria_artefacto import CategoriaArtefacto
from .artefacto import Artefacto
from .historial_artefacto import HistorialArtefacto
from .consumo_mensual import ConsumoMensual
from .consumo_artefacto import ConsumoArtefacto
from .recibo_luz import ReciboLuz
from .comparacion_consumo import ComparacionConsumo
from .recomendacion import Recomendacion

rx.ModelRegistry.register(UsuarioHogar)
rx.ModelRegistry.register(CategoriaArtefacto)
rx.ModelRegistry.register(Artefacto)
rx.ModelRegistry.register(HistorialArtefacto)
rx.ModelRegistry.register(ConsumoMensual)
rx.ModelRegistry.register(ConsumoArtefacto)
rx.ModelRegistry.register(ReciboLuz)
rx.ModelRegistry.register(ComparacionConsumo)
rx.ModelRegistry.register(Recomendacion)
