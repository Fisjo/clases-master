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

variable "zone" {
  type    = string
  default = "europe-west1-b"
}
