# Clase 2 · BigQuery

Dos laboratorios sobre las ventas de la tienda ficticia **Terra Taronja**, con datos sintéticos (semilla fija) y reproducibles.

| Carpeta | Qué se hace |
|---|---|
| [`lab01/`](lab01/README.md) | Carga una muestra de ventas (`datos/ventas.csv` y su esquema JSON) en BigQuery desde la consola y la consulta. Soluciones en `lab01/solucion/`. |
| [`lab02/`](lab02/README.md) | Carga 1.200.000 pedidos desde CSV con `bq load`, crea una tabla optimizada (particionada y con clustering) y compara costes. Scripts en `lab02/sql/`, soluciones en `lab02/solucion/`. |

Los CSV grandes del Lab 02 no se versionan (`salida/` está en `.gitignore`): se generan con Python 3.10 o posterior, sin dependencias.

```bash
cd almacenamiento-gcp/clase2
python3 generar_datos.py --output ./salida
python3 test_datos.py        # valida los datos con SQLite
```

`modelo.py` define esquemas y semilla; `generar_datos.py` y `test_datos.py` los usan.

> Pendiente: `test_datos.py` también valida un `ejercicio_final/` que todavía no está en el repositorio, así que esas pruebas fallan hasta añadirlo.
