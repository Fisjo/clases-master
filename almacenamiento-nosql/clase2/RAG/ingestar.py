#!/usr/bin/env python3
"""Pipeline de ingesta (RAG): PDFs de Cloud Storage -> chunks -> embeddings -> BigQuery.

Uso:  python3 ingestar.py              (procesa todos los PDF del bucket; se puede repetir sin duplicar)
Autenticación: credenciales de gcloud (gcloud auth application-default login). No usa API keys.
"""
import argparse
import io
import re
from datetime import datetime, timezone

from google import genai
from google.cloud import bigquery, storage
from google.genai import types
from pypdf import PdfReader

PROJECT_POR_DEFECTO = "edem-108"
REGION = "europe-west1"
TABLA = "rag.chunks"                          # dataset.tabla (creada por Terraform)

# Mismo modelo, dimensiones y normalización que en consultar.py: si difieren, la búsqueda falla en silencio.
MODELO, DIM, LOTE = "gemini-embedding-001", 768, 15
MAX_CHARS = 1000                              # tamaño máximo aproximado de un chunk

# Títulos numerados («2.1. El canal del crédito»): cortos y sin punto final (los párrafos sí lo llevan)
TITULO = re.compile(r"^\d+(\.\d+)*\.?\s+\S")
FIN_FRASE = re.compile(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿¡0-9])")


def es_titulo(linea: str) -> bool:
    linea = linea.strip()
    return bool(TITULO.match(linea)) and len(linea) <= 140 and not linea.endswith((".", ";", ":", ","))


def trocear(texto: str, max_chars: int = MAX_CHARS) -> list[tuple[str, str]]:
    """Devuelve [(seccion, texto_del_chunk)]. Cada chunk empieza con el título de su sección.

    El texto de un PDF trae las líneas partidas y casi sin saltos de párrafo, así que se corta por
    secciones (títulos numerados) y, dentro de cada una, por frases, repitiendo la última frase de un
    chunk al principio del siguiente (solape) para no dejar una idea a medias.
    shortcut: cuenta caracteres, no tokens, y solo reconoce títulos numerados; ajustar si el PDF es otro.
    """
    secciones, titulo, cuerpo = [], "Inicio", []
    for linea in texto.splitlines():
        if es_titulo(linea):
            if cuerpo:
                secciones.append((titulo, " ".join(cuerpo)))
            titulo, cuerpo = linea.strip(), []
        elif linea.strip():
            cuerpo.append(linea.strip())
    if cuerpo:
        secciones.append((titulo, " ".join(cuerpo)))

    chunks = []
    for titulo, cuerpo in secciones:
        actual, largo = [], 0
        for frase in FIN_FRASE.split(cuerpo):
            if actual and largo + len(frase) > max_chars:
                chunks.append((titulo, f"{titulo}\n{' '.join(actual)}"))
                actual, largo = [actual[-1]], len(actual[-1])
            actual.append(frase)
            largo += len(frase) + 1
        if actual:
            chunks.append((titulo, f"{titulo}\n{' '.join(actual)}"))
    return chunks


def embeber(cliente, textos: list[str]) -> list[list[float]]:
    """Vectores normalizados (norma 1). RETRIEVAL_DOCUMENT es el modo para textos que luego se buscan."""
    salida = []
    for i in range(0, len(textos), LOTE):
        r = cliente.models.embed_content(model=MODELO, contents=textos[i:i + LOTE], config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT", output_dimensionality=DIM))
        for e in r.embeddings:
            norma = sum(x * x for x in e.values) ** 0.5
            salida.append([x / norma for x in e.values])
    return salida


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", default=PROJECT_POR_DEFECTO)
    ap.add_argument("--bucket", help="por defecto <proyecto>-rag-docs")
    a = ap.parse_args()
    bucket = a.bucket or f"{a.project}-rag-docs"

    gemini = genai.Client(vertexai=True, project=a.project, location=REGION)
    bq = bigquery.Client(project=a.project)
    tabla = f"{a.project}.{TABLA}"

    pdfs = [b for b in storage.Client(project=a.project).list_blobs(bucket) if b.name.lower().endswith(".pdf")]
    if not pdfs:
        raise SystemExit(f"No hay PDFs en gs://{bucket}/ (sube los de docs/: gcloud storage cp docs/*.pdf gs://{bucket}/)")

    for blob in pdfs:
        texto = "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(blob.download_as_bytes())).pages)
        chunks = trocear(texto)
        vectores = embeber(gemini, [t for _, t in chunks])
        ahora = datetime.now(timezone.utc).isoformat()
        filas = [{"chunk_id": f"{blob.name}#{i}", "doc": blob.name, "seccion": sec, "chunk_index": i,
                  "gcs_uri": f"gs://{bucket}/{blob.name}", "texto": t, "embedding": v, "ingested_at": ahora}
                 for i, ((sec, t), v) in enumerate(zip(chunks, vectores))]

        # Repetir la ingesta no duplica: se borran los chunks anteriores del documento y se cargan los nuevos.
        # Se usa un job de CARGA (no streaming: BigQuery no deja borrar filas de streaming durante un rato).
        bq.query(f"DELETE FROM `{tabla}` WHERE doc = @doc", job_config=bigquery.QueryJobConfig(
            query_parameters=[bigquery.ScalarQueryParameter("doc", "STRING", blob.name)])).result()
        bq.load_table_from_json(filas, tabla, job_config=bigquery.LoadJobConfig(
            write_disposition=bigquery.WriteDisposition.WRITE_APPEND)).result()
        print(f"{blob.name[:60]}: {len(filas)} chunks -> {tabla}")


if __name__ == "__main__":
    main()
