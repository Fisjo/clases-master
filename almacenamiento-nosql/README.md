# Almacenamiento NoSQL y web en Google Cloud

Clases de almacenamiento fuera del modelo relacional en Google Cloud, con Terraform y credenciales de GCP (proyecto `edem-108`).

| Clase | Tema | Contenido |
|---|---|---|
| [`clase1/`](clase1/README.md) | Bigtable y Cloud Storage | `lab1`: cotizaciones en **Bigtable** con diseño de clave de fila y lecturas por prefijo (cuesta por hora). `lab2`: web estática del CV con **Tailwind CSS** publicada en un bucket (casi gratis). |
| [`clase2/`](clase2/README.md) | Embeddings y RAG en Vertex AI | `lab1.py`: chunking, tokenización, embeddings con `gemini-embedding-001` y comparación de similitudes (escalar, coseno, euclídea). `lab1-1.py`: cuánta precisión se pierde al reducir las dimensiones. `lab2.ipynb`: espacio vectorial de 45 textos, matriz de similitud, mapas interactivos, búsqueda semántica y clustering. `lab3.ipynb`: embeddings multimodales (`gemini-embedding-2`) con imágenes y texto, y un clasificador de frases. `RAG/`: pipeline de ingesta (PDF → BigQuery) y de recuperación (pregunta → `gemini-3.5-flash`) en dos scripts, con Terraform. |

Los `terraform.tfstate`, los `.terraform/` y los `node_modules/` no se suben a Git (ver el `.gitignore` de la raíz).
