# Clase 3 · BigLake

Tres laboratorios con proveedores que envían su catálogo en formatos distintos (CSV, NDJSON y Parquet). Todo vive en [`bigLake/`](bigLake/README.md), que también describe los datos y cómo regenerarlos.

| Lab | Qué se hace |
|---|---|
| [`bigLake/lab01/`](bigLake/lab01/README.md) | Terraform crea dataset y bucket, y se consulta el CSV del proveedor A con una **tabla externa**. Su `terraform/` también sube los seis archivos de `datos/`. |
| [`bigLake/lab02/`](bigLake/lab02/README.md) | **Tabla BigLake** sobre el NDJSON del proveedor B, con conexión, cuenta de prueba y permisos delegados (`terraform/` propio). |
| [`bigLake/lab03/`](bigLake/lab03/README.md) | Compara a los tres proveedores y mide su puntualidad. Su `terraform/` lee el estado de los labs 01 y 02, así que **hay que haberlos desplegado antes**. También contiene la limpieza completa de los tres labs. |

Cada lab guarda su estado local (`terraform.tfstate`, ignorado por Git) en su propia carpeta `terraform/`. Las soluciones SQL están en `labNN/solucion/`.
