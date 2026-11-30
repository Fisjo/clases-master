# Uso:  source terraform-env.sh   (desde la raíz del repo, o desde ~/.zshrc con la ruta absoluta)
#
# Define una función `terraform` que, en cualquier carpeta del repo, guarda el
# directorio de datos (.terraform) y la caché de providers en UNA sola carpeta:
#   <raiz>/.terraform/
#     plugin-cache/                  providers descargados (una copia)
#     projects/<ruta-del-proyecto>/  datos de init de cada proyecto (backend, módulos)
# El estado local (terraform.tfstate) y los .tf siguen en cada carpeta, así que el
# scope de cada ejercicio es el mismo de siempre: cd <carpeta> && terraform init/plan/apply.

_TF_REPO_ROOT="${${(%):-%x}:A:h}"   # zsh; para bash se corrige abajo
[ -n "$BASH_VERSION" ] && _TF_REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

terraform() {
  local rel="${PWD:A}"
  [ -z "$ZSH_VERSION" ] && rel="$(pwd -P)"
  case "$rel" in
    "$_TF_REPO_ROOT"/*) rel="${rel#"$_TF_REPO_ROOT"/}" ;;
    *) command terraform "$@"; return ;;   # fuera del repo: comportamiento normal
  esac
  mkdir -p "$_TF_REPO_ROOT/.terraform/plugin-cache"
  TF_DATA_DIR="$_TF_REPO_ROOT/.terraform/projects/$rel" \
  TF_PLUGIN_CACHE_DIR="$_TF_REPO_ROOT/.terraform/plugin-cache" \
    command terraform "$@"
}
