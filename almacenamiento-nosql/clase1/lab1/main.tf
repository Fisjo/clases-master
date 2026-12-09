resource "google_project_service" "bigtable" {
  service            = "bigtableadmin.googleapis.com"
  disable_on_destroy = false
}

resource "google_bigtable_instance" "precios" {
  name = "precios-demo"

  # Demo desechable: se puede borrar con terraform destroy.
  deletion_protection = false

  cluster {
    cluster_id   = "precios-demo-c1"
    zone         = var.zone
    num_nodes    = 1 # el mínimo; es lo que genera coste por hora
    storage_type = "SSD"
  }

  depends_on = [google_project_service.bigtable]
}

resource "google_bigtable_table" "precios" {
  name          = "precios"
  instance_name = google_bigtable_instance.precios.name

  column_family {
    family = "px" # open, high, low, close, volume
  }

  column_family {
    family = "meta" # name, exchange, currency
  }
}

# Retención: Bigtable borra solo las celdas de px con más de 2 años.
resource "google_bigtable_gc_policy" "px" {
  instance_name   = google_bigtable_instance.precios.name
  table           = google_bigtable_table.precios.name
  column_family   = "px"
  deletion_policy = "ABANDON"

  max_age {
    duration = "17520h"
  }
}

output "instance" {
  value = google_bigtable_instance.precios.name
}
