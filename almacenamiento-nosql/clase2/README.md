# Clase 2: embeddings y RAG en Vertex AI

Del texto al vector con `gemini-embedding-001` (proyecto `edem-108`, región `europe-west1`) y comparación de similitudes. Los scripts y notebooks de esta carpeta solo llaman a la API de embeddings y no crean recursos (la excepción es [`RAG/`](RAG/README.md), que despliega un bucket y una tabla de BigQuery con Terraform) (el coste es el de las llamadas, mínimo).

| Fichero | Qué hace |
|---|---|
| [`models.py`](models.py) | Comprueba el acceso con `gemini-embedding-001` (`europe-west1`) y `gemini-embedding-2` (`global`), e imprime las dimensiones de cada uno, y con el LLM `gemini-3.5-flash` (solo disponible en `global`). |
| [`lab1.py`](lab1.py) | Recorre el proceso con 10 frases de 4 temas (mascotas, economía, cocina, deporte): **chunking** (trozos con solape), **tokenización** (`count_tokens`), **embedding** (3072 dimensiones, norma 1) y **métricas** sobre los 45 pares: producto escalar, similitud y distancia coseno y distancia euclídea. Muestra que los pares del mismo tema quedan claramente por encima de los de temas distintos (coseno medio ≈ 0,86 frente a ≈ 0,69). |
| [`lab1-1.py`](lab1-1.py) | Reutiliza las frases de `lab1.py` y pide el embedding con 3072, 1536, 768, 256, 128 y 64 dimensiones (`output_dimensionality`). Mide qué se pierde frente a 3072: error del coseno, correlación de orden (Spearman), acierto del vecino más cercano y separación entre temas. Resultado de referencia: hasta 768 dimensiones casi no se pierde (Spearman 0,97 con un 75 % menos de memoria); por debajo de 256 el ranking se desordena. |
| [`lab2.ipynb`](lab2.ipynb) | Notebook guiado con 30 palabras y 15 frases de 3 temas (animales, tecnología, cocina). Construye el espacio vectorial (45 × 3072), calcula la **matriz de similitud coseno** y explica la **anisotropía**: sin centrar, hasta textos sin relación tienen coseno ≈ 0,78; restando el vector medio del corpus aparecen los bloques por tema. Incluye mapas **interactivos** (Plotly) en PCA 2D, t-SNE 2D y PCA 3D, búsqueda semántica con la consulta dibujada sobre el mapa, un caso de polisemia («ratón»), k-means sin etiquetas (ARI 0,48 sin centrar → 0,67 centrado) y ejercicios. |
| [`lab3.ipynb`](lab3.ipynb) | Notebook con **`gemini-embedding-2`** (multimodal) sobre las 3 fotos de [`img/`](img) (pizza, sushi y hamburguesa), 18 palabras y 9 frases que las describen y 10 palabras ajenas. Muestra la **brecha de modalidad** (imagen↔imagen ≈ 0,74 > texto↔texto ≈ 0,55 > imagen↔texto ≈ 0,38), la matriz de similitud, mapas interactivos con miniaturas, búsqueda cruzada imagen↔texto y un **clasificador de frases** que dice a qué imagen se parece o «ninguna» (umbral calibrado con las palabras ajenas; 12/12 en las frases de prueba). |
| [`RAG/`](RAG/README.md) | **RAG completo en dos scripts** sobre 3 PDF (regulación de la IA, política del BCE, educación financiera): `ingestar.py` lee los PDF de Cloud Storage, los trocea, calcula los embeddings y los carga en **BigQuery**; `consultar.py` vectoriza la pregunta, busca los chunks más cercanos con `VECTOR_SEARCH` y se los pasa a `gemini-3.5-flash`, que responde con fuentes (y no se llama al LLM si nada es relevante). Terraform mínimo (bucket, dataset y tabla) y sin API keys. |

## Conceptos

- **Norma:** longitud del vector. Los embeddings de 3072 dimensiones salen con norma 1, así que producto escalar y coseno coinciden. Los recortados no, y `lab1-1.py` los normaliza.
- **Anisotropía:** los embeddings ocupan un cono estrecho, así que el coseno entre textos sin relación sigue siendo alto. Centrar (restar el vector medio) mejora clustering y búsqueda.
- **Brecha de modalidad:** en un modelo multimodal, una imagen se parece más a otra imagen que a su propia descripción en texto. Por eso el umbral de un clasificador se calibra con datos de control en lugar de fijarlo a mano.
- **`gemini-embedding-2`:** una lista de contenidos en una sola llamada devuelve **un único** embedding combinado; hay que llamar una vez por elemento (a diferencia de `gemini-embedding-001`).
- **RAG:** el modelo no se entrena con los documentos; en cada pregunta se recuperan los fragmentos más cercanos y se pasan como contexto. Hay que usar el mismo modelo, dimensiones y normalización al ingestar y al consultar, `RETRIEVAL_DOCUMENT` para los chunks y `RETRIEVAL_QUERY` para la pregunta, y un umbral de relevancia para que el LLM no invente cuando no hay información.
- **Más dimensiones ≠ mucho más precisión:** hay rendimientos decrecientes (entrenamiento Matryoshka). Con 10 frases fáciles la pérdida real se nota poco.

## Ejecución

Requiere Python 3.10+, `numpy` y el SDK `google-genai` (`pip install numpy google-genai`; para los notebooks además `pandas scikit-learn plotly pillow matplotlib ipykernel`; `google-genai` no está en el `requirements.txt` de la raíz) y credenciales de GCP:

```bash
gcloud auth application-default login
cd almacenamiento-nosql/clase2
python3 models.py
python3 lab1.py
python3 lab1-1.py     # importa lab1.py: ejecútalo desde esta carpeta
jupyter notebook lab2.ipynb    # o ábrelo en VS Code y ejecuta las celdas en orden
jupyter notebook lab3.ipynb    # ejecútalo desde esta carpeta: lee las fotos de img/
```
