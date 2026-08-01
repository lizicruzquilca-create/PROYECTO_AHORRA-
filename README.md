#### ALUMNAS: 
* AGUILAR ILLANES, CELIA
* CRUZ QUILCA, LIZETH
  
# Ahorra+

Aplicación web para registrar artefactos del hogar, estimar el consumo eléctrico mensual, escanear recibos de luz (con OCR) y generar recomendaciones de ahorro de energía.

## Tecnologías

| Tecnología | Versión |
|---|---|
| Python | 3.11+ (recomendado 3.11 – 3.12) |
| Reflex | >= 0.9.0 |
| SQLModel | >= 0.0.24 |
| Base de datos | SQLite (local) / PostgreSQL (producción) |
| OCR | easyocr + PyMuPDF |
| Migraciones | Alembic |

## Estructura del proyecto

```
PROYECTO_AHORRA+/
├── ahorra_plus/            # Código principal de la app
│   ├── ahorra_plus.py      # App de Reflex (páginas + seed de datos)
│   ├── models/             # Modelos de base de datos
│   ├── states/             # Lógica de estado
│   ├── pages/              # Páginas de la aplicación
│   └── components/         # Componentes UI reutilizables
├── alembic/                # Migraciones de la base de datos
├── assets/                 # Recursos estáticos (logo, imágenes)
├── db/                     # Base de datos SQLite local
├── uploaded_files/         # Archivos subidos
├── rxconfig.py             # Configuración de Reflex (puertos, DB)
├── requirements.txt        # Dependencias
├── render.yaml             # Configuración de despliegue en Render
├── Procfile                # Comando de inicio en producción
└── alembic.ini             # Configuración de Alembic
```

## Requisitos previos

1. **Python 3.11 o superior** instalado. Verifica con:

   ```bash
   python --version
   ```

   > Se recomienda 3.11 o 3.12 para garantizar la compatibilidad de `easyocr` y `torch`.

2. **Git** (opcional, para clonar el repositorio).

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/lizicruzquilca-create/PROYECTO_AHORRA-.git
cd PROYECTO_AHORRA-
```

### 2. Crear y activar el entorno virtual

**Windows (PowerShell / CMD):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Windows (Git Bash):**

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

> Debes ver `(.venv)` al inicio del prompt.

### 3. Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> `easyocr` instala PyTorch, por lo que la instalación puede tardar varios minutos.

### 4. Configurar la base de datos

La app usa SQLite en `db/ahorra_plus.db` por defecto (definido en `rxconfig.py`). Para crear las tablas:

```bash
reflex db migrate
```

Este comando aplica las migraciones de Alembic. Si la carpeta `db/` no existe, se creará automáticamente.

> **Datos iniciales:** al ejecutar la app, el archivo `ahorra_plus/ahorra_plus.py` inserta automáticamente las categorías de artefactos y un usuario de prueba (`usuario@ahorraplus.com`).

## Ejecución

### Modo desarrollo

```bash
reflex run
```

Esto inicia dos servidores:

| Servicio | URL |
|---|---|
| Frontend (app) | http://localhost:3000 |
| Backend (API) | http://localhost:8000 |

### Modo producción (local)

```bash
reflex run --env prod
```

## Páginas de la aplicación

| Ruta | Descripción |
|---|---|
| `/` | Registrar artefactos |
| `/escanear` | Escanear recibo de luz (OCR) |
| `/consumo` | Consumo mensual estimado |
| `/mayor-consumo` | Artefactos de mayor consumo |
| `/recomendaciones` | Recomendaciones de ahorro |
| `/historial` | Historial mensual |
| `/comparar` | Comparar estimado vs. recibo |

> La primera vez que uses el escáner de recibos, `easyocr` descargará sus modelos de idioma (requiere conexión a internet) y podrá tardar unos segundos en procesar.

## Variables de entorno

| Variable | Descripción | Valor por defecto |
|---|---|---|
| `DB_URL` | Cadena de conexión a la base de datos | `sqlite:///db/ahorra_plus.db` |
| `PORT` | Puerto del backend | `8000` |
| `REFLEX_ENV_MODE` | Modo de ejecución | `dev` |

## Despliegue en producción (Render)

El proyecto incluye `render.yaml` y `Procfile` listos para desplegar en [Render](https://render.com):

1. Conecta tu cuenta de GitHub y el repositorio `PROYECTO_AHORRA-`.
2. Usa **Blueprint** con `render.yaml`; Render creará automáticamente:
   - El servicio web `ahorra-plus`.
   - La base de datos PostgreSQL `ahorra-db`.
3. La app quedará disponible en `https://ahorra-plus.onrender.com`.

El `Procfile` ejecuta `reflex run --env prod` al iniciar el servicio.

## Solución de problemas

| Problema | Solución |
|---|---|
| `reflex: no se encontró el comando` | Activa el entorno virtual (paso 2) y reinstala con `pip install -r requirements.txt`. |
| Error de permisos en `.venv` en Windows | Ejecuta la terminal como administrador o usa PowerShell. |
| `easyocr` tarda en la primera carga | Es normal: descarga los modelos. Asegúrate de tener conexión a internet. |
| La base de datos no tiene tablas | Ejecuta `reflex db migrate` desde la raíz del proyecto. |
| `pip install` falla por Python 3.13/3.14 | Instala Python 3.11 o 3.12 y crea el entorno virtual con esa versión. |
| Puerto 3000/8000 ocupado | Cambia los puertos en `rxconfig.py` o detén el proceso que los usa. |
