# Clase 1 · Cloud SQL (PostgreSQL)

Tres laboratorios seguidos sobre la tienda ficticia **Terra Taronja**, todos con la misma instancia de PostgreSQL en Cloud SQL (`terra-taronja-lab1`) y la base `terra_taronja`. Cada lab parte del resultado del anterior y tiene su propio `README.md` con el paso a paso (unos 40 minutos cada uno).

| Lab | Qué se hace |
|---|---|
| [`lab01/`](lab01/README.md) | Con **Terraform**, despliega una instancia de PostgreSQL 16 y la base `terra_taronja` (vacía). Se comprueba el acceso con una consulta en Cloud SQL Studio. Contiene `main.tf`, `variables.tf`, `versions.tf` y `terraform.tfvars.example` (cópialo a `terraform.tfvars` con tu `project_id`). |
| [`lab02/`](lab02/README.md) | Modelo relacional: se crean las cinco tablas (`01_crear_tablas.sql`), se cargan los datos (`02_datos_iniciales.sql`), se consultan los importes de los pedidos y se resuelven ejercicios (`04_ejercicios.sql`). Incluye comprobaciones y un script para reiniciar el lab. |
| [`lab03/`](lab03/README.md) | **Transacciones y concurrencia**: `COMMIT`/`ROLLBACK`, una compra completa en una transacción y dos sesiones `psql` simultáneas (bloqueos y stock). Las soluciones están en [`lab03/solucion/`](lab03/solucion/README.md). |

## Uso rápido

```bash
gcloud auth login
gcloud auth application-default login

cd almacenamiento-gcp/clase1/lab01
cp terraform.tfvars.example terraform.tfvars    # pon tu project_id
terraform init && terraform plan -out=lab1.tfplan && terraform apply lab1.tfplan
```

Los labs 2 y 3 son scripts `.sql` que se ejecutan en Cloud SQL Studio (lab 2) o en dos clientes `psql` desde Cloud Shell (lab 3). La instancia genera coste mientras exista; consérvala hasta terminar los labs y destrúyela después (`terraform destroy`).

Si cargas antes [`terraform-env.sh`](../../terraform-env.sh) (ver [`terraform/README.md`](../../terraform/README.md)), el `.terraform/` de `lab01` se guarda en el `.terraform/` único de la raíz del repo.
