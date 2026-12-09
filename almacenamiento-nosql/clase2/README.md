# Clase 2: embeddings en Vertex AI

Del texto al vector con `gemini-embedding-001` (proyecto `edem-108`, región `europe-west1`) y comparación de similitudes. Todos los scripts son de lectura: solo llaman a la API de embeddings, no crean recursos (el coste es el de las llamadas, mínimo).

| Fichero | Qué hace |
|---|---|
| [`models.py`](models.py) | Comprueba el acceso con `gemini-embedding-001` (`europe-west1`) y `gemini-embedding-2` (`global`) e imprime las dimensiones de cada uno. |
| [`lab1.py`](lab1.py) | Recorre el proceso con 10 frases de 4 temas (mascotas, economía, cocina, deporte): **chunking** (trozos con solape), **tokenización** (`count_tokens`), **embedding** (3072 dimensiones, norma 1) y **métricas** sobre los 45 pares: producto escalar, similitud y distancia coseno y distancia euclídea. Muestra que los pares del mismo tema quedan claramente por encima de los de temas distintos (coseno medio ≈ 0,86 frente a ≈ 0,69). |
| [`lab1-1.py`](lab1-1.py) | Reutiliza las frases de `lab1.py` y pide el embedding con 3072, 1536, 768, 256, 128 y 64 dimensiones (`output_dimensionality`). Mide qué se pierde frente a 3072: error del coseno, correlación de orden (Spearman), acierto del vecino más cercano y separación entre temas. Resultado de referencia: hasta 768 dimensiones casi no se pierde (Spearman 0,97 con un 75 % menos de memoria); por debajo de 256 el ranking se desordena. |
| [`lab2.ipynb`](lab2.ipynb) | Notebook guiado con 30 palabras y 15 frases de 3 temas (animales, tecnología, cocina). Construye el espacio vectorial (45 × 3072), calcula la **matriz de similitud coseno** y explica la **anisotropía**: sin centrar, hasta textos sin relación tienen coseno ≈ 0,78; restando el vector medio del corpus aparecen los bloques por tema. Incluye mapas **interactivos** (Plotly) en PCA 2D, t-SNE 2D y PCA 3D, búsqueda semántica con la consulta dibujada sobre el mapa, un caso de polisemia («ratón»), k-means sin etiquetas (ARI 0,48 sin centrar → 0,67 centrado) y ejercicios. |

## Conceptos

- **Norma:** longitud del vector. Los embeddings de 3072 dimensiones salen con norma 1, así que producto escalar y coseno coinciden. Los recortados no, y `lab1-1.py` los normaliza.
- **Anisotropía:** los embeddings ocupan un cono estrecho, así que el coseno entre textos sin relación sigue siendo alto. Centrar (restar el vector medio) mejora clustering y búsqueda.
- **Más dimensiones ≠ mucho más precisión:** hay rendimientos decrecientes (entrenamiento Matryoshka). Con 10 frases fáciles la pérdida real se nota poco.

## Ejecución

Requiere Python 3.10+, `numpy` y el SDK `google-genai` (`pip install numpy google-genai`; para el notebook además `pandas scikit-learn plotly ipykernel`; `google-genai` no está en el `requirements.txt` de la raíz) y credenciales de GCP:

```bash
gcloud auth application-default login
cd almacenamiento-nosql/clase2
python3 models.py
python3 lab1.py
python3 lab1-1.py     # importa lab1.py: ejecútalo desde esta carpeta
jupyter notebook lab2.ipynb    # o ábrelo en VS Code y ejecuta las celdas en orden
```
