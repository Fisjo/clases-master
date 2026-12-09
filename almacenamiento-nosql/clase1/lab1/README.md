# NoSQL · Lab 1 · Bigtable con Terraform (cotizaciones)

Demo básica: Terraform crea una instancia de **Bigtable** y una tabla `precios` con un año de cotizaciones diarias de 15 instrumentos, descargadas de Yahoo Finance (`yfinance`, fuente no oficial: válida para clase, no para producción).

| Tipo | Símbolos |
|---|---|
| Mag7 (`STOCK`) | AAPL, MSFT, GOOGL, AMZN, META, NVDA, TSLA |
| Europeas (`STOCK`) | ASML.AS, SAP.DE, SAN.MC |
| ETFs (`ETF`) | SPY, IWDA.AS |
| Cripto (`CRYPTO`) | BTC-EUR, ETH-EUR |
| Derivado (`FUTURE`) | ES=F (futuro E-mini S&P 500) |

## Diseño de la tabla

- **Clave de fila**: `TIPO#SIMBOLO#(9999999999 - epoch)`, por ejemplo `STOCK#AAPL#8232...`. Bigtable ordena por clave, así que cada activo queda agrupado y su fila más reciente es la primera. Se lee por prefijo (`CRYPTO#`, `STOCK#AAPL#`...).
- No se empieza la clave por la fecha: todas las escrituras de un día caerían en el mismo nodo (*hotspot*).
- Familia `px`: `open`, `high`, `low`, `close`, `volume` (con retención: Bigtable borra las celdas de más de 2 años).
- Familia `meta`: `name`, `exchange`, `currency`.

## Requisitos

Terraform 1.5 o posterior, la CLI `gcloud`, Python 3.10 o posterior y acceso al proyecto `edem-108`.

## Ejecución rápida

Con la autenticación hecha (`gcloud auth application-default login`):

```bash
cd almacenamiento-nosql/clase1/lab1
./run.sh            # terraform apply (pide yes) + carga + consultas
./run.sh destroy    # al terminar: borra la instancia
```

`run.sh` usa el `.venv` de la raíz del repositorio (lo crea si no existe) e instala ahí `requirements.txt`. Acepta otro proyecto como argumento: `./run.sh otro-project-id`.

## Ejecución paso a paso

Todo desde la carpeta del lab:

```bash
cd almacenamiento-nosql/clase1/lab1
```

**1. Autenticación** (una sola vez; Terraform y Python usan estas credenciales):

```bash
gcloud auth login
gcloud config set project edem-108
gcloud auth application-default login
```

**2. Desplegar con Terraform** (habilita la API, crea la instancia y la tabla; tarda unos minutos y **empieza a generar coste**):

```bash
terraform init
terraform plan
terraform apply          # escribe yes
```

Comprueba en la [consola de Bigtable](https://console.cloud.google.com/bigtable/instances) que aparece `precios-demo`.

**3. Preparar Python** con el `.venv` de la raíz del repositorio:

```bash
source ../../../.venv/bin/activate      # si no existe: python3 -m venv ../../../.venv
pip install -r requirements.txt
```

**4. Cargar las cotizaciones** (descarga de Yahoo Finance y escritura en Bigtable; imprime las filas de cada símbolo, unas 3.700 en total):

```bash
python cargar.py edem-108
```

**5. Consultar:**

```bash
python consultas.py edem-108
```

`consultas.py` muestra: los últimos 5 cierres de AAPL, el último cierre de cada cripto, una fila exacta, y una consulta que Bigtable **no** resuelve bien (`cierre > 100`, que obliga a escanear toda la tabla; en BigQuery sería un simple `WHERE`).

## 6. Limpieza

La instancia (1 nodo SSD, sin capa gratuita) cuesta por hora mientras exista. Al terminar:

```bash
terraform destroy      # escribe yes
```

Si repites la carga sin recrear la instancia, las filas conservan su clave, pero Bigtable no sobrescribe: guarda una nueva versión de cada celda con la hora de carga y las lecturas devuelven la más reciente. Las versiones antiguas ocupan espacio hasta que las borre la política de retención (2 años). Para empezar limpio, ejecuta `terraform destroy` y vuelve a desplegar.
