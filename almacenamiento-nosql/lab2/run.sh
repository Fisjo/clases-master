#!/usr/bin/env bash
# Compila Tailwind y publica la web en Cloud Storage.
# Uso: ./run.sh [PROJECT_ID]            (por defecto edem-108)
#      ./run.sh destroy [PROJECT_ID]    borra el bucket
set -euo pipefail
cd "$(dirname "$0")"

ACCION=apply
[ "${1:-}" = destroy ] && { ACCION=destroy; shift; }
PROJECT="${1:-edem-108}"

if [ "$ACCION" = apply ]; then
  npm install --silent
  npm run build --silent
fi
terraform init -input=false
terraform "$ACCION" -var "project_id=$PROJECT"
