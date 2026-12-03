"""Consultas de ejemplo sobre la tabla de precios. Uso: python consultas.py [PROJECT_ID]"""
import sys

from google.cloud import bigtable
from google.cloud.bigtable.row_set import RowSet

PROJECT = sys.argv[1] if len(sys.argv) > 1 else "edem-108"
tabla = bigtable.Client(project=PROJECT).instance("precios-demo").table("precios")


def prefijo(p: str) -> RowSet:
    rs = RowSet()
    rs.add_row_range_with_prefix(p)
    return rs


def val(fila, fam, col):
    return fila.cells[fam][col.encode()][0].value.decode()


print("1) Últimos 5 cierres de AAPL (prefijo + límite; la clave ya viene ordenada)")
for f in tabla.read_rows(row_set=prefijo("STOCK#AAPL#"), limit=5):
    print("  ", f.row_key.decode(), val(f, "px", "close"))

print("\n2) Último cierre de cada cripto (prefijo CRYPTO#)")
vistos = set()
for f in tabla.read_rows(row_set=prefijo("CRYPTO#")):
    s = f.row_key.decode().split("#")[1]
    if s not in vistos:  # la primera fila de cada símbolo es la más reciente
        vistos.add(s)
        print("  ", s, val(f, "px", "close"), val(f, "meta", "currency"))

print("\n3) Una fila concreta (lookup por clave exacta)")
primera = next(iter(tabla.read_rows(row_set=prefijo("FUTURE#ES=F#"), limit=1)))
f = tabla.read_row(primera.row_key)
print("  ", f.row_key.decode(), val(f, "meta", "name"), val(f, "px", "close"))

print("\n4) Lo que Bigtable NO hace bien: 'cierre > 100' no se puede indexar,")
print("   hay que leer toda la tabla y filtrar en cliente:")
n = sum(1 for f in tabla.read_rows() if float(val(f, "px", "close")) > 100)
print(f"   {n} filas con cierre > 100 (escaneo completo)")
