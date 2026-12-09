# NoSQL · Lab 2 · Web estática del CV en Cloud Storage

Un CV convertido en una página web estática (HTML + **Tailwind CSS**) y publicada con Terraform en un bucket de **Cloud Storage**. No hay servidor: Cloud Storage entrega los ficheros tal cual. La página incluye un botón para descargar el CV en PDF.

## Qué hay en la carpeta

| Fichero | Para qué sirve |
|---|---|
| `site/index.html` | La página. Contenido igual que el PDF, maquetado con clases de Tailwind. |
| `site/foto.jpg` | Foto de perfil (640 px, 54 KB; la original de 2048 px pesaba 2,3 MB). |
| `site/app.js` | JavaScript sin librerías que dibuja las visualizaciones interactivas. |
| `site/cv.pdf` | El CV original, que se descarga desde el botón. |
| `site/styles.css` | CSS generado por Tailwind (se versiona para que Terraform no necesite Node). |
| `input.css` | Entrada de Tailwind: importa el framework y define colores y fuentes. |
| `package.json` | Dependencias de Tailwind y el script `npm run build`. |
| `main.tf`, `variables.tf`, `versions.tf` | Terraform: bucket, acceso público y subida de ficheros. |
| `run.sh` | Compila el CSS y despliega (o destruye) con un solo comando. |

## Visualizaciones interactivas

Solo usan datos que aparecen en el CV; no hay cifras inventadas.

- **Pipeline de la tesis**: seis pestañas (universo, features, modelo, SHAP, backtest, robustez). Se navegan con ratón o con las flechas del teclado.
- **Ranking de IMC Prosperity**: eje logarítmico de 1 a 18.803 equipos con tu puesto (349). Al pasar el ratón o usar las flechas se ve el puesto y el percentil de cualquier posición.
- **Línea de tiempo**: formación, tutorías, EY y club de inversión por años. Al pasar el ratón o enfocar una barra se muestra su detalle. La línea discontinua es hoy.

## Qué crea Terraform

- `google_storage_bucket`: bucket `<project_id>-cv-web` en la ubicación `EU`, con acceso uniforme y `force_destroy` (la demo se borra entera con `destroy`).
- `google_storage_bucket_iam_member`: da `roles/storage.objectViewer` a `allUsers`, para que cualquiera pueda leer los ficheros.
- `google_storage_bucket_object`: un objeto por cada fichero de `site/` (`fileset`). El `Content-Type` se decide por la extensión (`html`, `css`, `js`, `jpg`, `pdf`); si añades otro tipo de fichero, añádelo a `content_types` en `main.tf`, si no el navegador descargaría el HTML en vez de mostrarlo.
- Una salida `url` con la dirección de la página.

Un bucket solo sirve `index.html` en la raíz si tiene dominio propio, así que la URL incluye `/index.html`:

```
https://storage.googleapis.com/<project_id>-cv-web/index.html
```

## Requisitos

Terraform 1.5 o posterior, Node.js (para compilar Tailwind), la CLI `gcloud` y acceso al proyecto `edem-108`.

## Lanzamiento rápido

```bash
gcloud auth application-default login      # una sola vez
cd almacenamiento-nosql/clase1/lab2
./run.sh                 # npm install + build + terraform apply (pide yes)
./run.sh destroy         # al terminar: borra el bucket
```

Otro proyecto: `./run.sh otro-project-id`. Otro nombre de bucket: `terraform apply -var bucket_name=mi-bucket-unico`.

## Lanzamiento paso a paso

Desde `almacenamiento-nosql/clase1/lab2`:

**1. Autenticación** (Terraform usa estas credenciales):

```bash
gcloud auth login
gcloud config set project edem-108
gcloud auth application-default login
```

**2. Compilar el CSS.** Solo hace falta si cambias `index.html` o `input.css`:

```bash
npm install
npm run build        # escribe site/styles.css
```

**3. Desplegar:**

```bash
terraform init
terraform plan
terraform apply      # escribe yes
```

**4. Abrir la web.** Copia la dirección de la salida `url` (o `terraform output url`) en el navegador. Comprueba que el botón *Download CV (PDF)* descarga el PDF.

## Actualizar el contenido

Edita `site/index.html`, ejecuta `npm run build` y `terraform apply`. Terraform compara el MD5 de cada fichero y solo vuelve a subir los que han cambiado. Si cambias el PDF, mantén el nombre `site/cv.pdf`. Los navegadores pueden conservar la versión anterior hasta 5 minutos (`cache_control = public, max-age=300`).

## Problemas habituales

- **`apply` falla en `google_storage_bucket_iam_member`**: la organización de GCP prohíbe dar acceso a `allUsers` (política de prevención de acceso público). Hay que usar un proyecto sin esa restricción.
- **Error 409 al crear el bucket**: el nombre ya existe en otro proyecto, porque son únicos en todo Google Cloud. Usa `-var bucket_name=...`.
- **La página se ve sin estilos**: falta `site/styles.css` o está desactualizado. Ejecuta `npm run build` y vuelve a aplicar.

## Limpieza

```bash
./run.sh destroy      # o: terraform destroy
```

El coste de esta demo es prácticamente cero (unos pocos KB almacenados), pero conviene borrarla igualmente.

## Pendiente

El enlace de LinkedIn del PDF original es un marcador (`linkedin.com/in/TU-USUARIO`), por eso la web no lo muestra. Cuando tengas la URL real, corrígela en el PDF y añádela al `<nav>` de `index.html`.
