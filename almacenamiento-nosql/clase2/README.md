# Clase 2: embeddings en Vertex AI

Clase en curso. De momento solo contiene [`models.py`](models.py), que comprueba el acceso al proyecto `edem-108` con dos modelos de embeddings de Gemini y muestra cuántas dimensiones devuelve cada uno:

| Modelo | Región |
|---|---|
| `gemini-embedding-001` | `europe-west1` |
| `gemini-embedding-2` | `global` |

## Ejecución

Requiere Python 3.10+, el SDK `google-genai` (`pip install google-genai`, no está en el `requirements.txt` de la raíz) y credenciales de GCP:

```bash
gcloud auth application-default login
python3 almacenamiento-nosql/clase2/models.py
```
