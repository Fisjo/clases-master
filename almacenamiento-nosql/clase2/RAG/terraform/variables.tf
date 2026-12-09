variable "project_id" {
  description = "ID del proyecto GCP."
  type        = string
  nullable    = false
  default     = "edem-108"
}

variable "region" {
  description = "Región de Cloud Run, Cloud Storage, BigQuery y los embeddings (el trigger debe coincidir con la del bucket)."
  type        = string
  default     = "europe-west1"
}
