# Repositorio de clases de Máster de IA, Data & Cloud @ EDEM Escuela de Empresarios

Este repositorio reúne los ejercicios y apuntes de las clases del máster: Python, Git y GitHub Actions, Docker, Terraform, vibecoding con agentes de IA, almacenamiento en Google Cloud (Cloud SQL, BigQuery, BigLake), almacenamiento NoSQL (Bigtable), webs estáticas en Cloud Storage y embeddings en Vertex AI, SQL con PostgreSQL, APIs con FastAPI y Data Science con NumPy, pandas y visualización, además de un reto final que integra SQL, Python y Docker. No se trata de un proyecto de producción, sino de un espacio para practicar y documentar cada clase (casi todas tienen su propio `README.md`).

## Estructura del repositorio

- `python/clase-python1/clase1.py`: archivo principal de práctica de Python. Aquí se trabajan conceptos básicos como:
  - variables
  - cadenas de texto
  - listas y diccionarios
  - tuplas
  - operadores
  - condicionales
  - comparaciones y asignaciones

- `python/clase-python2/clase2.py`: segunda clase de Python. Se trabajan:
  - sets
  - repaso de diccionarios y condicionales
  - bucles (`for` y `while`)
  - funciones (básicas, docstrings, parámetros por defecto)
  - funciones lambda

- `python/clase-python3/clase3.py`: tercera clase de Python. Se trabajan:
  - entrada de datos con `input()`
  - casting (conversión de tipos)
  - redondeo con `round()`
  - control de bucles con `break` y `continue`
  - manejo de errores con `try`, `except` y `finally`
  - módulos propios (`python/clase-python3/modules/`: `mates.py` y `saludos.py`)

- `git/`: clases de Git y GitHub, con sus apuntes en [`git/README.md`](git/README.md). Contiene varios archivos y scripts sencillos (`app.py`, `interes-compuesto.py`, `numeros-aleatorios.py`, `fichero.txt`, `documento-main.txt`), pero su objetivo real era practicar el flujo de trabajo. Se trabajan:
  - ramas, commits, merges y resolución de conflictos
  - pull requests y flujo de trabajo colaborativo
  - Git por línea de comandos (`init`, `clone`, `add`, `commit`, `push`, `pull`, `fetch`, `log`, `diff`, `restore`, `revert`, `switch`, `merge`, `remote`)
  - fork y remoto `upstream`
  - reglas de protección de ramas (*branch protection rules*): PR obligatoria, aprobaciones, checks, bloqueo de force push
  - `CODEOWNERS`: revisores obligatorios por fichero o carpeta
  - plantilla de pull request (`PULL_REQUEST_TEMPLATE.md`)
  - `.gitignore`

- `.github/`: configuración de GitHub del repositorio:
  - `CODEOWNERS`: propietarios del código (hoy, `/README.md` pertenece a `@Fisjo`)
  - `PULL_REQUEST_TEMPLATE.md`: texto precargado en cada nueva pull request
  - `workflows/`: workflows de GitHub Actions (ver `github-actions/` más abajo)

- `github-actions/`: cuarta clase, dedicada a GitHub Actions. Contiene los apuntes (`info-clase.md`) y un script de ejemplo (`escaneo_seguridad.py`). Los workflows están en `.github/workflows/` (GitHub solo detecta los que están directamente en esa carpeta) y sus archivos de datos JSON en `.github/workflows/data/`. Se trabajan:
  - estructura de un workflow (`on`, `jobs`, `runs-on`, `steps`)
  - triggers manuales con `workflow_dispatch` e `inputs`
  - uso de acciones (`uses`) como `actions/checkout`
  - variables de entorno (`env`), secretos (`secrets`) y variables del repo (`vars`)
  - matrices de estrategia (`strategy.matrix`)
  - dependencias entre jobs (`needs`) y condicionales (`if`)
  - outputs entre steps y entre jobs (`$GITHUB_OUTPUT`)
  - artefactos (`upload-artifact` / `download-artifact`)
  - filtros de rama y ruta en `push`
  - programación con `cron`
  - contenedores de servicio (Postgres)
  - validación de JSON con una acción de la comunidad
  - un desafío final (`20.desafio_final.yaml`) que integra todo lo anterior

- `docker/`: clases de Docker, cada una con un `README.md` que explica la presentación correspondiente:
  - [`clase-docker1`](docker/clase-docker1/README.md): kernel, máquinas virtuales, contenedores, Dockerfile, imágenes y primeros comandos.
  - [`clase-docker2`](docker/clase-docker2/README.md): `requirements.txt`, bind mounts, `ENTRYPOINT`/`CMD`, entorno Linux, puertos con Nginx e inspección de errores. Incluye `precios.py` y `test_precios.py`, junto con su propio `Dockerfile` y `requirements.txt` (`pytest` y `hypothesis`) para ejecutar los tests.
  - [`clase-docker3`](docker/clase-docker3/README.md): Docker Compose, volúmenes y PostgreSQL + pgAdmin.

- `sql/`: clases de SQL.
  - [`clase-sql1`](sql/clase-sql1/README.md): `CREATE TABLE`, `ALTER TABLE`, `INSERT`, `SELECT` con `WHERE`, `ORDER BY`, `LIMIT`, funciones, `GROUP BY`/`HAVING`, `UPDATE` y `DELETE` sobre la tabla `peliculas`.
  - [`clase-sql2`](sql/clase-sql2/README.md): relaciones entre tablas (primary key, foreign key; 1:1, 1:N y N:M), diseño y diagramas con dbdiagram.io, `REFERENCES` y `INNER`/`LEFT`/`RIGHT`/`FULL OUTER JOIN` con `IS NULL`, varias tablas y `GROUP BY`.
  - [`clase-sql3`](sql/clase-sql3/README.md): entregable (`Entregable.sql`) sobre `departamentos`, `empleados` y `proyectos`: tablas relacionadas, comparación de `INNER`/`LEFT`/`RIGHT`/`FULL OUTER JOIN` y subconsultas en el `WHERE` (`AVG`, `MAX`, búsqueda de un `id`).
  - [`sql-reto-final`](sql/sql-reto-final/README.md): reto final. PostgreSQL y una aplicación Python (`main.py`, con `psycopg`) en contenedores con Docker Compose; consulta la tabla `videojuegos` y la imprime. Incluye `consultas.sql`, `requirements.txt`, `.env.example`, `.dockerignore` y `.gitignore`; el `Dockerfile` y el `docker-compose.yml` solo se explican en su README, no están en el repositorio.

- `apis/`: clases de APIs con FastAPI, con sus apuntes en [`apis/README.md`](apis/README.md):
  - `clase1/`: [`ejercicio2.md`](apis/clase1/ejercicio2.md) (qué es una API, importancia, APIs populares y una prueba real con PokéAPI), [`ejercicio3.py`](apis/clase1/ejercicio3.py) (primera app FastAPI con 5 endpoints: rutas, parámetros de ruta, JSON y modelos de Pydantic) y [`ejercicio6.py`](apis/clase1/ejercicio6.py) (API de notas con CRUD, paginación por offset y por cursor, y errores RFC 9457).
  - `clase2/`: ejercicios con su propio `readme*.md`:
    - [`06b-mysql-database`](apis/clase2/06b-mysql-database/readme06b.md): API sobre una base de datos MySQL en Docker (PyMySQL, SQL con parámetros, `JOIN`, transacciones y errores de integridad).
    - [`08-basic-auth`](apis/clase2/08-basic-auth/readme08.md): autenticación Basic Auth con contraseñas hasheadas con `bcrypt`.
    - [`09-api-key-auth`](apis/clase2/09-api-key-auth/readme09.md): autenticación con API key (hash SHA-256, mostrar una sola vez, rotar y revocar).
    - [`10-public-api`](apis/clase2/10-public-api/readme10.md): consumo de una API pública (OpenWeatherMap) con `httpx`, y claves en `.env`.
    - [`11-jwt-auth`](apis/clase2/11-jwt-auth/readme11.md): autenticación con JWT (access y refresh tokens, claims `exp`/`iss`/`aud`/`jti`, `/logout` con revocación).

- `terraform/`: clases de Terraform e IaC (Pedro Nieto), con su resumen en [`terraform/README.md`](terraform/README.md). Cada carpeta con ficheros `.tf` es un proyecto de Terraform independiente; los `providers.tf` y `variables.tf` de Google Cloud están una sola vez en `terraform/_shared/gcp/` (enlazados con symlinks) y, para no tener un `.terraform/` (~125 MB de provider) por ejercicio, el script [`terraform-env.sh`](terraform-env.sh) (`source terraform-env.sh`) hace que todos los proyectos del repo, incluido `almacenamiento-gcp/clase1/lab01`, usen un único `.terraform/` en la raíz con una sola copia de cada provider (el estado sigue siendo independiente por carpeta):
  - `clase1/clase1.tf`: crea un repositorio de GitHub completo con código (repositorio, ramas `main` y `develop`, colaborador, protección de ramas, secret de Actions y commit/push de un fichero generado). No declara los providers: hay que añadirlos antes de ejecutarlo.
  - `clase2/`: ejercicio local con los providers `local` y `random`: variables de distintos tipos (`string`, `number`, `bool`, `list`, `map`, `object`), `terraform.tfvars` y un nombre aleatorio con `random_pet` que se guarda en un fichero.
  - `clase2/google/`: despliega una VM `e2-micro` de Compute Engine en Google Cloud con el provider `google` (necesita credenciales de GCP).
  - `clase3/recap/`: recap en Google Cloud (necesita credenciales de GCP): dos VMs `e2-micro` (Debian y Ubuntu) cuya imagen y tamaño de disco salen de las variables `os` (mapa) y `size`, un bucket de Cloud Storage y el estado guardado en un backend remoto `gcs` (bucket `bucket-nacho-2`, que debe existir antes del `init`).
  - `clase3/ejercicio1/`: servicio de Cloud Run (`hangman`) con un `output` de la URL. `clase3/ejercicio2/`: bucket y VM alineados con el estado existente (sin reemplazos en el `plan`). `clase3/ejercicio3/`: esqueleto vacío.
  - Se trabajan: IaC frente a configuración manual, estado deseado y `terraform.tfstate`, flujo `init` → `validate` → `plan` → `apply` → `destroy`, providers, variables (incluida una `sensitive`), dependencias (implícitas y `depends_on`) y estado remoto (backend `gcs`).

- `almacenamiento-gcp/`: clases de almacenamiento en Google Cloud sobre la tienda ficticia Terra Taronja, con el resumen en [`almacenamiento-gcp/README.md`](almacenamiento-gcp/README.md). Cada clase tiene sus labs numerados (`lab01`, `lab02`...):
  - [`clase1`](almacenamiento-gcp/clase1/README.md): **Cloud SQL** (PostgreSQL). `lab01` instancia y base desplegadas con Terraform (genera coste), `lab02` modelo relacional de cinco tablas, carga de datos, consultas y ejercicios en Cloud SQL Studio, `lab03` transacciones (`BEGIN`/`COMMIT`/`ROLLBACK`) y concurrencia con dos sesiones `psql`.
  - [`clase2`](almacenamiento-gcp/clase2/README.md): **BigQuery**. `lab01` carga y consulta una muestra de ventas, `lab02` carga 1,2 M de pedidos con `bq load` y compara tablas optimizadas. Incluye `generar_datos.py` (datos reproducibles) y `test_datos.py`.
  - [`clase3`](almacenamiento-gcp/clase3/README.md): **BigLake**. `lab01` tabla externa sobre un CSV, `lab02` tabla BigLake con conexión y permisos delegados, `lab03` comparación de tres proveedores (CSV, NDJSON, Parquet) y limpieza completa. Cada lab con Terraform tiene su propia carpeta `terraform/`.

- [`almacenamiento-nosql/`](almacenamiento-nosql/README.md): clases de almacenamiento NoSQL y web en Google Cloud, con Terraform y credenciales de GCP (generan coste mientras existan, salvo el lab 2, casi gratuito).
  - [`clase1`](almacenamiento-nosql/clase1/README.md):
    - [`lab1`](almacenamiento-nosql/clase1/lab1/README.md): **Bigtable**. Carga un año de cotizaciones de 15 instrumentos (Mag7, europeas, ETFs, cripto y un futuro) descargadas con `yfinance` y las consulta con Python según el diseño de la clave de fila. La instancia cuesta por hora.
    - [`lab2`](almacenamiento-nosql/clase1/lab2/README.md): **Cloud Storage**. Web estática del CV (HTML + **Tailwind CSS** compilado, con foto, gráficas interactivas en JavaScript y el CV en PDF) publicada en un bucket con Terraform.
  - [`clase2`](almacenamiento-nosql/clase2/README.md): embeddings en **Vertex AI** con `gemini-embedding-001` y el SDK `google-genai`: `lab1.py` (chunking, tokenización, embeddings y similitudes: producto escalar, coseno y euclídea entre 10 frases), `lab1-1.py` (qué precisión se pierde al reducir de 3072 a 64 dimensiones) y `lab2.ipynb` (notebook con matriz de similitud coseno, mapas interactivos PCA/t-SNE, búsqueda semántica y clustering) `lab3.ipynb` (embeddings multimodales con `gemini-embedding-2`: 3 imágenes de comida, palabras y frases en el mismo espacio y un clasificador de frases con umbral calibrado) y [`RAG/`](almacenamiento-nosql/clase2/RAG/README.md) (RAG completo en dos scripts: `ingestar.py` carga en BigQuery los embeddings de 3 PDF guardados en Cloud Storage y `consultar.py` responde con `gemini-3.5-flash` usando los chunks más cercanos; Terraform mínimo y sin API keys). `models.py` comprueba el acceso a los modelos, incluido `gemini-3.5-flash`.

- `vibe-coding/`: curso de vibecoding de David Ortega (EDEM), con el resumen en [`vibe-coding/README.md`](vibe-coding/README.md): cómo construir software con un agente de programación (Claude Code u OpenCode). Incluye el `CLAUDE.md` con las reglas de trabajo del curso y `ejercicio-calculadora/`, una calculadora de hipoteca (sistema francés) en `index.html` con la lógica en `calc.js` y sus tests en `calc.test.js`. Se trabajan: las cuatro piezas de un buen encargo, contexto del proyecto (`CLAUDE.md` / `AGENTS.md`), modo plan, pasos pequeños con git, verificación, claves en `.env`, seguridad y publicación.

- `data-science/clase1/numpy.ipynb`: primera clase de Data Science, un notebook de Jupyter sobre NumPy. Cada celda de código tiene encima una celda de markdown que la explica, y termina con retos prácticos (simular las bicis disponibles en una red de estaciones, temperaturas, etc.). Se trabajan las siguientes funciones, métodos y atributos de NumPy:
  - **Importación y versión:** `import numpy as np`, `np.__version__`
  - **Atributos de un array:** `shape`, `ndim`, `size`, `dtype`
  - **Crear arrays:** `np.array()`, `np.zeros()`, `np.ones()`, `np.arange()`, `np.linspace()`
  - **Tipos y conversión:** `astype()`, `np.round()`
  - **Cambiar la forma:** `reshape()` (incluido `-1` para calcular una dimensión automáticamente)
  - **Números aleatorios:** `np.random.default_rng()` (con semilla), `integers()`, `random()`, `poisson()`
  - **Indexado y slicing:** índices, `[fila, columna]`, `[:, col]`, `[::-1]` y listas de índices
  - **Copias:** `copy()`
  - **Máscaras booleanas y condiciones:** comparaciones, `&`, `sum()`, `mean()`
  - **Posiciones y condicionales:** `np.argwhere()`, `np.where()`
  - **Ordenar:** `np.sort()`
  - **Operaciones entre arrays:** suma, resta y multiplicación elemento a elemento, `np.cumsum()`, `np.cumprod()`, `np.diff()`, `np.clip()`
  - **Comprobaciones:** `np.array_equal()`

- `data-science/clase2/pandas.ipynb`: segunda clase de Data Science, un notebook de Jupyter sobre pandas, con el mismo formato (una celda de markdown explicativa sobre cada celda de código). Usa los datos de `data-science/clase2/data/` (`stations.csv`, `usage_hourly.csv` y `weather_daily.json`, entre otros) sobre una red de bicis compartidas. Se trabajan las siguientes funciones y métodos de pandas:
  - **Estructuras:** `pd.Series()`, `pd.DataFrame()`, `columns`, `dtypes`
  - **Cargar datos:** `pd.read_csv()`, `pd.read_json()`
  - **Explorar:** `head()`, `describe()`, `isna()`, `duplicated()`, `nunique()`, `value_counts()`
  - **Columnas nuevas:** asignación directa, `round()`, `np.where()`
  - **Seleccionar y filtrar:** `loc`, `iloc`, `query()`, máscaras booleanas con `&`, `str.contains()`
  - **Ordenar:** `sort_values()` (varias columnas y orden por columna), `tolist()`
  - **Limpieza:** `copy()`, `drop_duplicates()`, `between()`, `reset_index()`
  - **Fechas:** `pd.to_datetime()`, accesor `.dt` (`date`, `hour`, `day_name()`, `dayofweek`)
  - **Agrupar y rellenar nulos:** `groupby()`, `ffill()`, `bfill()`, `fillna()`, `transform()`, `median()`
  - **Texto:** `str.strip()`, `str.lower()`, `str.title()`
  - **Retos:** valores imposibles, estaciones grandes del centro, ranking de lecturas, limpieza de duplicados, fechas, nulos y distritos

- `data-science/clase3/mathplot-seaborn.ipynb`: tercera clase de Data Science, un notebook de Jupyter sobre visualización con Matplotlib y Seaborn. Reutiliza los datos de la red de bicis de `data-science/clase2/data/` (`stations.csv`, `stations_clean.csv`, `usage_hourly.csv`, `weather_daily.json` y `rentals_by_hour.csv`), con rutas relativas `../clase2/data/...`. Empieza con una limpieza (duplicados, valor centinela `999` como dato ausente, `merge` con las estaciones, columnas de hora y día de la semana) y continúa con retos y análisis exploratorios. Se trabajan:
  - **Importación:** `matplotlib.pyplot as plt`, `seaborn as sns`
  - **Figuras y ejes:** `plt.subplots()` (una figura o una cuadrícula), `figsize`, `tight_layout()`, `plt.show()`
  - **Gráficos con Matplotlib:** líneas (`plot`), barras (`bar`, `barh`, `plot(kind="bar")`), histogramas (`hist`), dispersión (`scatter`), `fill_between()`, `axhline()`, `axvline()`, `axvspan()`, `annotate()`
  - **Personalización:** títulos, etiquetas de ejes, leyendas, rejilla, colores, formato de fechas (`DateFormatter`, `DayLocator`) y etiquetas sobre las barras (`bar_label`)
  - **Gráficos con Seaborn:** `histplot()`, `boxplot()`, `stripplot()` y `heatmap()`
  - **Preparación de datos para graficar:** `groupby()`, `pivot_table()`, `unstack()`, `merge()`, `pd.cut()`, `idxmax()` / `idxmin()`
  - **Retos:** el mes día a día, media por día de la semana, cuatro gráficos en una figura, perfil horario por distrito en fin de semana, bicis disponibles en laborables frente a fines de semana y mapa de calor día x hora
  - **Análisis exploratorio (EDA):** cuántos alquileres menos hay en fin de semana, qué distritos se vacían por la mañana y cuánto baja el uso con lluvia

## Objetivos de aprendizaje

Este proyecto busca practicar:

- fundamentos de Python
- manejo de tipos de datos
- uso de estructuras como listas, diccionarios y tuplas
- uso de condicionales y operadores
- bucles, sets y funciones (incluidas las lambda)
- lectura de datos del usuario, casting y redondeo
- control de flujo en bucles (`break`, `continue`)
- gestión de errores con `try` / `except` / `finally`
- organización del código en módulos
- escritura de tests automáticos
- escritura de funciones simples
- entrada y salida por consola
- lógica de programación básica
- trabajo con Git y GitHub en equipo
- Git por línea de comandos: commits, ramas, merges, conflictos y deshacer cambios
- colaboración en GitHub: pull requests, forks, reglas de protección de ramas, `CODEOWNERS` y plantillas de PR
- automatización con GitHub Actions: workflows, jobs, matrices, artefactos, outputs, secretos y servicios
- contenedores con Docker: imágenes, Dockerfile, volúmenes y Docker Compose
- infraestructura como código con Terraform: providers, variables de distintos tipos, `tfvars`, dependencias, plan/apply, estado remoto en Google Cloud Storage y gestión de GitHub y Google Cloud como código
- Cloud SQL en Google Cloud: desplegar PostgreSQL con Terraform, modelar tablas, y practicar transacciones y concurrencia
- almacenamiento NoSQL en Google Cloud: diseño de la clave de fila en Bigtable, lecturas por prefijo y límites frente a SQL, publicación de una web estática (HTML y Tailwind CSS) en Cloud Storage con Terraform y embeddings y RAG en Vertex AI: tokenización, chunking, similitud coseno, compromiso entre dimensiones y precisión, embeddings multimodales y recuperación de chunks en BigQuery para un LLM
- desarrollo con agentes de programación (vibecoding): planificar, trabajar en pasos pequeños, verificar con tests y revisar la seguridad
- conexión de una aplicación Python a PostgreSQL
- SQL en PostgreSQL: tablas, consultas, agregados, relaciones con claves foráneas, `JOIN` y subconsultas
- APIs REST con FastAPI: rutas, métodos HTTP, parámetros, validación con Pydantic, códigos de estado, paginación y errores estándar (RFC 9457)
- acceso a MySQL desde una API: SQL con parámetros, transacciones y errores de integridad
- autenticación de APIs: Basic Auth, API keys y JWT (access y refresh tokens)
- consumo de APIs públicas externas con `httpx` y manejo de claves en `.env`
- análisis de datos con NumPy: arrays, indexado, máscaras booleanas, números aleatorios y operaciones vectorizadas
- análisis de datos con pandas: `DataFrame`, filtrado, limpieza, fechas, agrupaciones y tratamiento de nulos
- visualización de datos con Matplotlib y Seaborn: gráficos de líneas, barras, histogramas, dispersión y mapas de calor, y análisis exploratorio (EDA)

## Requisitos

Necesitas tener instalado:

- Python 3 (para las clases de `apis/` hace falta **3.10 o superior**)
- Git
- Docker y Docker Compose (para las clases de `docker/` y el reto final de `sql/`)
- Para los notebooks de `data-science/`: Jupyter (o VS Code con la extensión Jupyter) y NumPy, pandas, Matplotlib y Seaborn (`pip install numpy pandas matplotlib seaborn ipykernel`)
- Para `apis/`: FastAPI y sus dependencias (`pip install "fastapi[standard]" bcrypt PyJWT httpx python-dotenv PyMySQL cryptography`) y, para `06b-mysql-database`, Docker
- Para `terraform/`: [Terraform](https://developer.hashicorp.com/terraform/install) un token de GitHub (`GITHUB_TOKEN`) para `clase1` y credenciales de Google Cloud para `clase2/google` y `clase3`
- Para `almacenamiento-gcp/`: Terraform, la CLI `gcloud` y un proyecto de GCP con facturación (Cloud SQL Admin API en la clase 1, con Cloud Shell y `psql` en el lab 3; BigQuery y Cloud Storage en las clases 2 y 3; Python 3.10+ para generar datos, y `pyarrow` para validar los de la clase 3)
- Para `almacenamiento-nosql/`: Terraform, la CLI `gcloud` y acceso al proyecto de GCP; Python 3.10+ para el lab 1 de la clase 1 (Bigtable, `yfinance`) y la clase 2 (`google-genai` y `numpy`; para los notebooks `pandas`, `scikit-learn`, `plotly`, `pillow` e `ipykernel`; para `RAG/`, `google-cloud-bigquery`, `google-cloud-storage` y `pypdf`, ver su `requirements.txt`), y Node.js para compilar Tailwind en el lab 2
- Para `vibe-coding/ejercicio-calculadora`: Node.js (para ejecutar los tests con `node --test`)
- Un cliente de PostgreSQL para las clases de SQL: pgAdmin (de [clase-docker3](docker/clase-docker3/README.md)) o la extensión PostgreSQL de VS Code

## Cómo ejecutarlo

Se recomienda usar **un único entorno virtual para todo el repositorio**, en la raíz (`.venv`, que ya está en el `.gitignore`). Hace falta Python 3.10 o superior (el 3.9 del sistema en macOS no vale para `apis/`):

```bash
python3 -m venv .venv            # con un Python 3.10+ (por ejemplo, el de Homebrew)
source .venv/bin/activate
pip install numpy pandas matplotlib seaborn ipykernel pytest hypothesis \
            "fastapi[standard]" bcrypt PyJWT httpx python-dotenv PyMySQL cryptography "psycopg[binary]"
```

Para ejecutar los scripts de la carpeta de Git:

```bash
cd git
python3 app.py
python3 interes-compuesto.py
python3 numeros-aleatorios.py
```

Para las APIs (con el `.venv` activado; el detalle de cada ejercicio está en [`apis/README.md`](apis/README.md)):

```bash
cd apis/clase1
fastapi dev ejercicio3.py        # o ejercicio6.py

cd ../clase2/08-basic-auth       # o 09-api-key-auth, 10-public-api, 11-jwt-auth
fastapi dev app.py               # documentación interactiva en http://127.0.0.1:8000/docs
```

Los ejercicios `06b-mysql-database` (MySQL con `docker compose up -d --wait`) y `10-public-api` (clave de OpenWeatherMap en su `.env`) necesitan preparación previa, explicada en [`apis/README.md`](apis/README.md). Los ficheros `.env` no se suben a Git.

Para ejecutar el ejemplo introductorio de Python:

```bash
cd python/clase-python1
python3 clase1.py
```

Para ejecutar la segunda clase de Python:

```bash
cd python/clase-python2
python3 clase2.py
```

Para ejecutar la tercera clase de Python:

```bash
cd python/clase-python3
python3 clase3.py
```

Para los notebooks de Data Science, ábrelos en VS Code o Jupyter, elige un kernel de Python con NumPy, pandas, Matplotlib y Seaborn instalados y ejecuta las celdas en orden. El notebook de pandas carga los datos con rutas relativas (`./data/...`) y el de visualización con `../clase2/data/...`, así que cada uno debe ejecutarse desde su carpeta:

```bash
pip install numpy pandas matplotlib seaborn ipykernel
jupyter notebook data-science/clase1/numpy.ipynb
jupyter notebook data-science/clase2/pandas.ipynb
jupyter notebook data-science/clase3/mathplot-seaborn.ipynb
```

Para los tests de la clase Docker 2:

```bash
cd docker/clase-docker2
docker build -t mis-tests .
docker run --rm mis-tests
```

Para la clase de GitHub Actions, los workflows se lanzan desde la pestaña **Actions** del repositorio (**Run workflow**). El script de ejemplo se puede probar en local:

```bash
python3 github-actions/escaneo_seguridad.py .github/workflows/data/ventas.json
```

Para el desafío final hay que crear antes el secreto `DISCORD_WEBHOOK` en Settings → Secrets and variables → Actions.

Para Terraform, cada clase se ejecuta desde su carpeta (detalle en [`terraform/README.md`](terraform/README.md)). Opcionalmente, carga una vez por terminal `source terraform-env.sh` (desde la raíz del repo): así todos los proyectos (`terraform/` y `almacenamiento-gcp/clase1/lab01`) guardan sus datos de `init` y los providers en un único `.terraform/` en la raíz, en vez de uno por carpeta. Los comandos son los mismos y cada carpeta conserva su estado; la primera vez hay que repetir `terraform init` en cada proyecto. La clase 1 necesita declarar antes los providers:

```bash
cd terraform/clase1
export GITHUB_TOKEN=<tu_token>
terraform init
terraform plan -var "password=<secreto>"
terraform apply -var "password=<secreto>"
```

La clase 2 es local y no necesita credenciales:

```bash
cd terraform/clase2
terraform init
terraform apply
terraform destroy
```

La parte de Google Cloud (`clase2/google`) necesita credenciales de GCP y crea una VM que puede generar coste:

```bash
cd terraform/clase2/google
gcloud auth application-default login
terraform init
terraform apply
terraform destroy
```

La clase 3 también usa Google Cloud. `recap` (dos VMs y un bucket, con el estado en el bucket remoto `bucket-nacho-2`, que debe existir antes) y `ejercicio1`, `ejercicio2` y `ejercicio3` son proyectos independientes:

```bash
cd terraform/clase3/recap      # o ejercicio1, ejercicio2, ejercicio3
gcloud auth application-default login
terraform init
terraform apply
terraform destroy
```

Para el lab 1 de Cloud SQL (el resto de labs de `almacenamiento-gcp/` se describen en [`almacenamiento-gcp/README.md`](almacenamiento-gcp/README.md)):

```bash
cd almacenamiento-gcp/clase1/lab01
gcloud auth application-default login
cp terraform.tfvars.example terraform.tfvars    # y pon tu project_id
terraform init
terraform apply
```

Para la calculadora de vibecoding, abre `vibe-coding/ejercicio-calculadora/index.html` en el navegador y lanza los tests con:

```bash
cd vibe-coding/ejercicio-calculadora
node --test
```

Para el reto final de SQL (requiere el `docker-compose.yml` y el `Dockerfile` del proyecto local, ver [su README](sql/sql-reto-final/README.md)):

```bash
cd sql/sql-reto-final
cp .env.example .env          # y edita la contraseña
docker compose up -d db
# ejecuta consultas.sql sobre pruebadb (ver README del reto)
docker compose up --build app
```

## Nota importante

La carpeta `git/` no es un proyecto funcional complejo ni un producto final. Fue principalmente una práctica para aprender a trabajar con Git, ramas, merges, pull requests, forks y reglas de protección. La parte más importante de ese ejercicio era el proceso de colaboración y manejo del repositorio, no la lógica del programa en sí.

## Estado del proyecto

Proyecto de aprendizaje en curso: se va ampliando con cada clase del máster (Python, Git y GitHub Actions, Docker, Terraform, vibecoding, almacenamiento en Google Cloud (Cloud SQL, BigQuery, BigLake), almacenamiento NoSQL (Bigtable, Cloud Storage y embeddings en Vertex AI), SQL (junto con el reto final de SQL), APIs con FastAPI y Data Science con NumPy, pandas y visualización con Matplotlib y Seaborn).
