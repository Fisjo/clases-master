variable "project_id" {
  description = "ID del proyecto GCP."
  type        = string
  nullable    = false
  default     = "edem-108"
}

variable "region" {
  type    = string
  default = "europe-west1"
}

variable "bucket_name" {
  description = "Nombre global único del bucket. Vacío = <project_id>-cv-web."
  type        = string
  default     = ""
}
