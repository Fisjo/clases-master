# RAG en Google Cloud: dos scripts

Sin API keys: todo usa Vertex AI con las credenciales de `gcloud`.

```
ingestar.py    PDF en Cloud Storage ─> texto ─> chunks ─> embeddings (gemini-embedding-001) ─> BigQuery rag.chunks
consultar.py   pregunta ─> embedding ─> VECTOR_SEARCH en BigQuery ─> chunks relevantes + pregunta ─> gemini-3.5-flash ─> respuesta
```

El modelo **no se entrena** con los documentos: en cada pregunta recibe como contexto los fragmentos más cercanos.

| Fichero | Qué es |
|---|---|
| `docs/` | PDFs de la base de conocimiento (regulación de la IA, política monetaria del BCE, educación financiera). |
| `ingestar.py` | Lee los PDF del bucket, los trocea por secciones y frases, calcula los vectores y los carga en BigQuery. Se puede repetir sin duplicar. |
| `consultar.py` | Busca los 4 chunks más cercanos y se los pasa a Gemini. Si ninguno es relevante, no llama al LLM. |
| `test_ingestar.py` | Tests del troceado. |
| `terraform/` | Lo mínimo: bucket, dataset y tabla de BigQuery (6 recursos). |

## Ejecución

```bash
gcloud auth login && gcloud auth application-default login
cd almacenamiento-nosql/clase2/RAG

terraform -chdir=terraform init
terraform -chdir=terraform apply                 # pide yes
gcloud storage cp docs/*.pdf gs://edem-108-rag-docs/

pip install -r requirements.txt                  # mejor con el .venv de la raíz
python3 ingestar.py
python3 consultar.py "¿Qué objetivo de inflación tiene el BCE?"
python3 consultar.py                             # modo interactivo

terraform -chdir=terraform destroy               # al terminar
```

Otro proyecto: `-var project_id=...` en Terraform y `--project ...` en los scripts. Tests: `python -m pytest test_ingestar.py`.

## Decisiones que importan

- **Mismos modelo, dimensiones y normalización en los dos scripts** (`gemini-embedding-001`, 768, norma 1). Si difieren no hay error, pero la búsqueda falla en silencio. Chunks con `RETRIEVAL_DOCUMENT`, preguntas con `RETRIEVAL_QUERY`.
- **Umbral de relevancia 0,36** (distancia coseno), calibrado con estos PDF: las preguntas del tema salen a ≤ 0,27 y las ajenas a ≥ 0,45. Con documentos de otro tema, revísalo.
- **Carga por job, no streaming:** BigQuery no deja borrar filas de streaming durante un rato, y la ingesta borra los chunks anteriores de cada PDF antes de cargar los nuevos.
- `gemini-3.5-flash` solo existe en la región `global`; los embeddings, el bucket y BigQuery van en `europe-west1`.

## Límites

Solo PDF con texto (no escaneados). Los títulos se detectan con un patrón numerado (`2.1. Título`). El troceado cuenta caracteres, no tokens. Con unos cientos de chunks la búsqueda exacta de BigQuery basta; con decenas de miles convendría un índice vectorial.
