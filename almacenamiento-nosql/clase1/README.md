# Clase 1: Bigtable y web estática en Cloud Storage

Primera clase: dos labs que usan servicios de Google Cloud fuera del modelo relacional, ambos desplegados con Terraform. Cada lab tiene su `README.md` con el paso a paso, un `run.sh` que lo ejecuta entero y un `destroy` para limpiar.

| Lab | Servicio | Contenido | Coste |
|---|---|---|---|
| [`lab1/`](lab1/README.md) | **Bigtable** | Un año de cotizaciones de 15 instrumentos (acciones, ETFs, cripto y un futuro) descargadas con `yfinance`. Diseño de la clave de fila `TIPO#SIMBOLO#(9999999999 - epoch)`, lecturas por prefijo y una consulta que Bigtable no resuelve bien. | 1 nodo SSD, por hora: borra la instancia al terminar. |
| [`lab2/`](lab2/README.md) | **Cloud Storage** | Web estática del CV: HTML con **Tailwind CSS** compilado, foto, gráficas interactivas en JavaScript (pipeline de la tesis, ranking en escala logarítmica y línea de tiempo) y el CV en PDF como descarga. | Prácticamente cero. |

## Requisitos

- Terraform 1.5 o posterior, la CLI `gcloud` y acceso al proyecto `edem-108` (se puede cambiar con `./run.sh otro-project-id`).
- Lab 1: Python 3.10 o posterior. Usa el `.venv` de la raíz del repositorio.
- Lab 2: Node.js, para compilar Tailwind.

```bash
gcloud auth login
gcloud auth application-default login
```

## Ejecución

```bash
cd almacenamiento-nosql/clase1/lab1    # o lab2
./run.sh                        # despliega (pide yes) y ejecuta el lab
./run.sh destroy                # limpia
```

Los `terraform.tfstate`, los `.terraform/` y los `node_modules/` no se suben a Git (ver el `.gitignore` de la raíz).
