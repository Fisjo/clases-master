# Almacenamiento en Google Cloud

Tres clases sobre la tienda ficticia **Terra Taronja**, con datos sintéticos. Cada clase tiene su `README.md` y sus labs numerados (`lab01`, `lab02`...), con el paso a paso, soluciones en `solucion/` y, si hace falta infraestructura, su propio `terraform/`.

| Clase | Tema | Contenido |
|---|---|---|
| [`clase1/`](clase1/README.md) | Cloud SQL (PostgreSQL) | `lab01` despliega la instancia con Terraform, `lab02` modelo relacional y consultas, `lab03` transacciones y concurrencia. |
| [`clase2/`](clase2/README.md) | BigQuery | `lab01` carga y consulta una muestra de ventas, `lab02` carga 1,2 M de pedidos y compara tablas optimizadas. Incluye el generador de datos. |
| [`clase3/`](clase3/README.md) | BigLake | `bigLake/lab01` tabla externa (CSV), `lab02` tabla BigLake con permisos delegados (NDJSON), `lab03` comparación de tres proveedores y limpieza. |

## Requisitos

Terraform 1.5 o posterior, la CLI `gcloud` y un proyecto de GCP con facturación vinculada. Los labs que despliegan recursos generan coste mientras existan: sigue la limpieza de cada clase (`terraform destroy`; en la clase 3, la del Lab 03).

```bash
gcloud auth login
gcloud auth application-default login
```

Los `terraform.tfvars` reales, los `terraform.tfstate` y los `.terraform/` no se suben a Git; cada carpeta `terraform/` incluye un `terraform.tfvars.example`. Si cargas antes [`terraform-env.sh`](../terraform-env.sh) (ver [`terraform/README.md`](../terraform/README.md)), los `.terraform/` se guardan en uno único en la raíz del repo.
