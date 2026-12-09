locals {
  bucket = var.bucket_name != "" ? var.bucket_name : "${var.project_id}-cv-web"

  content_types = {
    html = "text/html; charset=utf-8"
    css  = "text/css; charset=utf-8"
    pdf  = "application/pdf"
    js   = "text/javascript; charset=utf-8"
    jpg  = "image/jpeg"
  }
}

resource "google_storage_bucket" "web" {
  name     = local.bucket
  location = "EU"

  uniform_bucket_level_access = true
  force_destroy               = true # demo desechable: destroy borra también los ficheros

  website {
    main_page_suffix = "index.html"
  }
}

# Lectura pública de los ficheros (es una web). Falla si la organización prohíbe allUsers.
resource "google_storage_bucket_iam_member" "publico" {
  bucket = google_storage_bucket.web.name
  role   = "roles/storage.objectViewer"
  member = "allUsers"
}

resource "google_storage_bucket_object" "site" {
  for_each = fileset("${path.module}/site", "*")

  bucket        = google_storage_bucket.web.name
  name          = each.value
  source        = "${path.module}/site/${each.value}"
  content_type  = local.content_types[reverse(split(".", each.value))[0]]
  cache_control = "public, max-age=300"
}

output "url" {
  value = "https://storage.googleapis.com/${google_storage_bucket.web.name}/index.html"
}
