# Infraestructura mínima del RAG: un bucket para los PDF y un dataset/tabla de BigQuery para los chunks.
# Los dos scripts (ingestar.py y consultar.py) se ejecutan en local con las credenciales de gcloud.

resource "google_project_service" "apis" {
  for_each           = toset(["storage.googleapis.com", "bigquery.googleapis.com", "aiplatform.googleapis.com"])
  service            = each.value
  disable_on_destroy = false
}

resource "google_storage_bucket" "docs" {
  name                        = "${var.project_id}-rag-docs"
  location                    = var.region
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = true # demo desechable: destroy borra también los PDF

  depends_on = [google_project_service.apis]
}

resource "google_bigquery_dataset" "rag" {
  dataset_id                 = "rag"
  location                   = var.region
  delete_contents_on_destroy = true

  depends_on = [google_project_service.apis]
}

resource "google_bigquery_table" "chunks" {
  dataset_id          = google_bigquery_dataset.rag.dataset_id
  table_id            = "chunks"
  deletion_protection = false

  schema = jsonencode([
    { name = "chunk_id", type = "STRING", mode = "REQUIRED", description = "documento#nº de chunk" },
    { name = "doc", type = "STRING", mode = "REQUIRED", description = "nombre del PDF en el bucket" },
    { name = "seccion", type = "STRING", mode = "NULLABLE", description = "título de la sección" },
    { name = "chunk_index", type = "INTEGER", mode = "REQUIRED" },
    { name = "gcs_uri", type = "STRING", mode = "REQUIRED" },
    { name = "texto", type = "STRING", mode = "REQUIRED" },
    { name = "embedding", type = "FLOAT", mode = "REPEATED", description = "gemini-embedding-001, 768 dims, norma 1" },
    { name = "ingested_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])
}
