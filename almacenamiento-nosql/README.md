# Almacenamiento NoSQL y web en Google Cloud

Clases de almacenamiento fuera del modelo relacional en Google Cloud, con Terraform y credenciales de GCP (proyecto `edem-108`).

| Clase | Tema | Contenido |
|---|---|---|
| [`clase1/`](clase1/README.md) | Bigtable y Cloud Storage | `lab1`: cotizaciones en **Bigtable** con diseño de clave de fila y lecturas por prefijo (cuesta por hora). `lab2`: web estática del CV con **Tailwind CSS** publicada en un bucket (casi gratis). |
| [`clase2/`](clase2/README.md) | Embeddings en Vertex AI | En curso: `models.py` comprueba el acceso a los modelos de embeddings de Gemini. |

Los `terraform.tfstate`, los `.terraform/` y los `node_modules/` no se suben a Git (ver el `.gitignore` de la raíz).
