# Base de datos 
  ### importante 
  - los modelpos ban en `src/models`
  - cada modelo en su propio archivo
  - usa los modelos de reflex
  - no uses sql directo usa el ORM de reflex
# tablas principales 

### usuario_hogar
- id_usuario
- nombres
- apellidos
- correo
- password_hash
- fecha_creacion

### categoria_artefacto
- id_categoria
- nombre_categoria
- descripcion

### artefacto
- id_artefacto
- id_usuario
- id_categoria
- nombre
- potencia_watts
- horas_uso_dia
- costo_kwh
- estado

### historial_artefacto
- id_historial_artefacto
- id_artefacto
- fecha_cambio
- potencia_watts
- horas_uso_dia
- costo_kwh

### consumo_mensual
- id_consumo_mensual
- id_usuario
- mes
- anio
- consumo_total_kwh
- monto_estimado

### consumo_artefacto
- id_consumo_artefacto
- id_consumo_mensual
- id_artefacto
- consumo_kwh
- monto_estimado

### recibo_luz
- id_recibo
- id_usuario
- fecha_carga
- archivo_recibo
- texto_ocr
- consumo_leido_kwh
- monto_total
- tipo_archivo

### comparacion_consumo
- id_comparacion
- id_usuario
- id_consumo_mensual
- id_recibo
- diferencia_kwh
- diferencia_soles
- resultado

### recomendacion
- id_recomendacion
- id_usuario
- id_artefacto
- descripcion
- fecha_generacion
- tipo_recomendacion