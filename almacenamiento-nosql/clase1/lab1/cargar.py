"""Descarga 1 año de cotizaciones diarias (yfinance) y las escribe en Bigtable.

Clave de fila: TIPO#SIMBOLO#(9999999999 - epoch). La fecha invertida deja la fila
más reciente de cada activo la primera al leer por prefijo.
Uso: python cargar.py [PROJECT_ID]
"""
import sys
import calendar

import yfinance as yf
from google.cloud import bigtable

from instrumentos import INSTRUMENTOS

PROJECT = sys.argv[1] if len(sys.argv) > 1 else "edem-108"
tabla = bigtable.Client(project=PROJECT).instance("precios-demo").table("precios")

total = 0
for simbolo, tipo, nombre, mercado, divisa in INSTRUMENTOS:
    df = yf.Ticker(simbolo).history(period="1y", interval="1d", auto_adjust=False)
    if df.empty:
        print(f"AVISO: sin datos para {simbolo}")
        continue
    filas = []
    for ts, r in df.iterrows():
        epoch = calendar.timegm(ts.date().timetuple())  # fecha local del mercado, a medianoche UTC
        fila = tabla.direct_row(f"{tipo}#{simbolo}#{9999999999 - epoch}".encode())
        for col, v in (("open", r["Open"]), ("high", r["High"]), ("low", r["Low"]),
                       ("close", r["Close"]), ("volume", r["Volume"])):
            fila.set_cell("px", col, f"{v:.4f}".encode())
        for col, v in (("name", nombre), ("exchange", mercado), ("currency", divisa)):
            fila.set_cell("meta", col, v.encode())
        filas.append(fila)
    errores = [s for s in tabla.mutate_rows(filas) if s.code != 0]
    assert not errores, f"{simbolo}: {errores[:3]}"
    total += len(filas)
    print(f"{simbolo:8} {len(filas)} filas")
print(f"Total: {total} filas")
