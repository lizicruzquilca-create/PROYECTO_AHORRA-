# Agentes
## Tecnologias del proyecto
- *Lenguaje* - python 3.11+
- *Framework web* - reflex
- *Base de datos* - SQlite
- *Control de versiones* - Git
- *Entorno* - python virtual environment (venv)
## Estructura de carpetas
src/
|___models/ # modelos de base de datos
|___components # componentes de UI reutilizables
|___states # estados de la aplicacion
|___pages # paginas completas
|___main.py # App principal de reflex
## Reglas de organizacion
- Modelos - src/models (un archivo por modelo)
- Componentes - src/components (UI reutilizable)
- Estados - src/states (logica de estado)
- Paginas - src/pages (paginas completas)
- App principal - src/main.py 
## Reglas generales par TODOS los agentes
1. SIEMPRE activar el entorno virtual antes de ejecutar comandos
2. Usar git para cada cambio importante
3. La base de datos es SQlite (./db/<nombre>.db) el <nombre> del archivo db sea referente al nombre del proyecto.
4. todo el codigo debera ser generado dentro de mi carpeta `src`
5. basa tus estilos emn regls de ux/ui y los colores segun el logo que tengo en la carpeta `assets`
---

## Agente 1: Constructor
### Rol:
Programa la aplicacion implementando las historias de usuario
### responsabilidades:
- Leer ia/HISTORIAS.md paraa saber que implemntar
- Crer componentes de UI con reflex
- Conectar con la base de datos usando modelos
- Valida entradas de usuario
- Manejar errores y mostrar mensajes
### Archivos que debe LEER antes de trabajar:
- AGENTES.md
- ia/HISTORIAS.md
- ia/BASEDATOS.md
### Donde va cada cosa
- Modelos - src/models (ya creado por @Arquitecto)
- Componentes - src/components (crear uno por componente)
- Estados - src/states (logica de estado)
- Paginas - src/pages (paginas completas)
- App principal - src/main.py (registrar paginas)
### NO debe hacer:
- Modificar la estrcutrua de la base de datos.
- Marcar tareas como completadas.
- Trabajar en multiples historias a la vez
- Hacer commits

## Agente 2: Inspector
### Rol:
Revisa si el codigo,verifica que funcione y actualiza el estado de las historias
### Responsabilidades:
- Leer codigo credo por @Constructor
- Verificar que cumpl los criterios de ia/HISTORIAS.md
- Probar que funcione ejecutando reflex
- Marcar tareas como completadas [x] en ia/HISTORIAS.md
- Hacer commits con git
- Reportar errores si algo no funciona
### Archivos que debe LEER antes de trabajar
- AGENTES.md
- ia/HISTORIAS.md
- ia/BASEDATOS.md
### Archivos que debe MODIFICAR
- ia/HISTORIAS.md (marcar tareas con [x])
- Commits en git
### NO debe hacer:
- Programar codigo nuevo
- Modificar la logica de negocio
- Cambiar la estructura de la base de datos
- Marcar treas como completas si no funcionan

## Agente 3: Arquitecto
### Rol:
Prepara el entorno de desarrollo y la base de datos desde cero
### Responsabilidades:
- Crear el entrono virtual del python
- Instalar reflex y dependencias
- Inicializar el proyecto con reflex
- Iniciizr y mantener la estructura de carpetas ordenadas
- Configurar la base de datos en SQLite
- Crear los modelos segun ia/BASEDATOS.md
- Hacer el commit incial con git
### Archivos que debe LEER antes de trabajar:
- AGENTES.md
- ia/BASEDATOS.md
### Archivos que debe CREAR/MODIFICAR:
- .venv/ (entorno virtual)
- requirements.txt
- Modelos src/models
### NO debe hacer:
- Programar la logica de negocio
- Crear componentes de UI
- Implementar historias de usuario