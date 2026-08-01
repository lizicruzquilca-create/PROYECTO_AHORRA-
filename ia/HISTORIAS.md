Perfecto. Entonces te lo dejo en un **formato formal, claro y listo para tu informe**, usando el estilo de **historias de usuario** con su prioridad y criterios de aceptación, que es una forma común de documentar requisitos en proyectos ágiles.

## HU-01: Registrar artefactos eléctricos
**Como usuario del hogar, quiero registrar mis artefactos eléctricos para conocer cuánto consume cada uno y saber cuáles generan más gasto.**

**Prioridad:** Alta

**Criterios de aceptación:**
- [x] El sistema debe permitir ingresar el nombre del artefacto.
- [x] El sistema debe permitir ingresar la potencia en watts.
- [x] El sistema debe permitir ingresar las horas de uso por día.
- [x] El sistema debe permitir ingresar el costo por kWh.
- [x] El sistema debe validar que los campos obligatorios no estén vacíos.
- [x] El sistema debe mostrar un mensaje claro si algún dato es incorrecto.
- [x] El sistema debe guardar el artefacto correctamente.
- [x] El sistema debe permitir editar o eliminar el artefacto después de guardarlo.
- [x] El sistema debe confirmar al usuario que el registro fue exitoso.
- [x] El sistema debe usar estos datos para calcular el consumo mensual.
## HU-02: Escanear recibo de luz
**Como usuario del hogar, quiero escanear mi recibo de luz para ver mi gasto mensual sin escribir todo manualmente.**

**Prioridad:** Alta

**Criterios de aceptación:**
- [x] El sistema debe permitir subir una foto, captura de pantalla o PDF del recibo.
- [x] El sistema debe permitir escanear desde el celular o desde la computadora.
- [x] El sistema debe extraer datos importantes del recibo mediante OCR.
- [x] El sistema debe mostrar el consumo mensual detectado.
- [x] El sistema debe mostrar el monto total si el recibo lo incluye.
- [x] El sistema debe permitir revisar los datos antes de guardarlos.
- [x] El sistema debe avisar si el archivo no se puede leer bien.
- [x] El sistema debe permitir volver a intentar el escaneo si falla.
- [x] El sistema debe comparar el recibo con el consumo mensual calculado por los artefactos.
##  HU-03: Ver consumo mensual total
**Como usuario del hogar, quiero ver el consumo mensual total de mi casa para entender cuánto estoy gastando en electricidad.**

**Prioridad:** Alta

**Criterios de aceptación:**
-  [] El sistema debe sumar el consumo de todos los artefactos registrados.
- [] El sistema debe mostrar el total mensual en kWh.
- [] El sistema debe mostrar el costo mensual estimado en soles.
- [] El sistema debe guardar el historial mensual.
- [] El sistema debe permitir comparar el consumo del mes actual con el mes anterior.
- [] El sistema debe mostrar si el consumo aumentó o disminuyó.
- [] El sistema debe mostrar el resultado de forma clara y sencilla.

## HU-04: Identificar el artefacto de mayor consumo
**Como usuario del hogar, quiero saber cuál es el artefacto que más consume energía para tomar decisiones de ahorro.**

**Prioridad:** Alta

**Criterios de aceptación:**
- [] El sistema debe analizar todos los artefactos registrados.
- [] El sistema debe identificar el de mayor consumo mensual.
- [] El sistema debe resaltar ese artefacto en pantalla.
- [] El sistema debe mostrar su consumo en kWh y en soles.
- [] El sistema debe permitir comparar ese consumo con el total mensual del hogar.
- [] El sistema debe informar si hay empate entre dos o más artefactos.
- [] El sistema debe actualizar este cálculo cada vez que cambien los datos. 
## HU-05: Generar recomendaciones de ahorro
**Como usuario del hogar, quiero recibir recomendaciones de ahorro según mi consumo para reducir mi gasto de electricidad.**

**Prioridad:** Media

**Criterios de aceptación:**
- [] El sistema debe generar recomendaciones automáticas.
- [] El sistema debe mostrar consejos simples y claros.
- [] El sistema debe adaptar las recomendaciones según el artefacto que más consume.
- [] El sistema debe incluir consejos sobre standby, focos y uso de aparatos.
- [] El sistema debe mostrar al menos una recomendación si hay datos suficientes.
- [] El sistema debe mostrar recomendaciones generales si todavía no hay suficientes datos. 

## HU-06: Ver historial mensual de consumo
**Como usuario del hogar, quiero ver el historial mensual de consumo para saber si mi gasto sube o baja con el tiempo.**

**Prioridad:** Media

**Criterios de aceptación:**
- [] El sistema debe guardar el consumo de cada mes.
- [] El sistema debe mostrar los meses en orden.
- [] El sistema debe permitir ver meses anteriores.
- [] El sistema debe mostrar si el consumo aumentó o disminuyó.
- [] El sistema debe mostrar el dato de forma clara.
- [] El sistema debe conservar el historial aunque el usuario cierre la aplicación.)

## HU-07: Comparar consumo mensual con el recibo
**Como usuario del hogar, quiero comparar el consumo mensual estimado de la app con el consumo real del recibo de luz para saber si estoy gastando más de lo esperado.**

**Prioridad:** Alta

**Criterios de aceptación:**
- [] El sistema debe mostrar el consumo mensual calculado por la app.
- [] El sistema debe mostrar el consumo leído del recibo.
- [] El sistema debe comparar ambos valores.
- [] El sistema debe indicar si el consumo real es mayor, menor o similar.
- [] El sistema debe mostrar una explicación fácil de entender.
- [] El sistema debe guardar la comparación por mes.
- [] El sistema debe permitir revisar comparaciones anteriores.

## Orden recomendado de desarrollo
Para que tu app sea útil desde el inicio, conviene desarrollar primero estas historias:
1. Registrar artefactos.
2. Escanear recibo de luz.
3. Ver consumo mensual total.
4. Comparar consumo mensual con el recibo.
5. Identificar el artefacto de mayor consumo.
6. Generar recomendaciones de ahorro.
7. Ver historial mensual de consumo. 

