#!/usr/bin/env bash
# Despliega Bigtable, carga las cotizaciones y lanza las consultas.
# Uso: ./run.sh [PROJECT_ID]      (por defecto edem-108)
#      ./run.sh destroy [PROJECT_ID]   borra la instancia (deja de generar coste)
set -euo pipefail
cd "$(dirname "$0")"

ACCION=apply
[ "${1:-}" = destroy ] && { ACCION=destroy; shift; }
PROJECT="${1:-edem-108}"
VENV="../../../.venv"   # entorno único del repositorio

gcloud auth application-default print-access-token >/dev/null 2>&1 \
  || { echo "Falta autenticación: gcloud auth application-default login"; exit 1; }

terraform init -input=false
if [ "$ACCION" = destroy ]; then
  terraform destroy -var "project_id=$PROJECT"
  exit 0
fi
terraform apply -var "project_id=$PROJECT"   # pide confirmación (yes)

[ -d "$VENV" ] || python3 -m venv "$VENV"
"$VENV/bin/pip" install -q -r requirements.txt
"$VENV/bin/python" cargar.py "$PROJECT"
"$VENV/bin/python" consultas.py "$PROJECT"
echo "Listo. Cuando termines: ./run.sh destroy"
