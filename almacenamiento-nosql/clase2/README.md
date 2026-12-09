# Clase 2: embeddings en Vertex AI

Del texto al vector con `gemini-embedding-001` (proyecto `edem-108`, región `europe-west1`) y comparación de similitudes. Todos los scripts son de lectura: solo llaman a la API de embeddings, no crean recursos (el coste es el de las llamadas, mínimo).

| Fichero | Qué hace |
|---|---|
| [`models.py`](models.py) | Comprueba el acceso con `gemini-embedding-001` (`europe-west1`) y `gemini-embedding-2` (`global`) e imprime las dimensiones de cada uno. |
| [`lab1.py`](lab1.py) | Recorre el proceso con 10 frases de 4 temas (mascotas, economía, cocina, deporte): **chunking** (trozos con solape), **tokenización** (`count_tokens`), **embedding** (3072 dimensiones, norma 1) y **métricas** sobre los 45 pares: producto escalar, similitud y distancia coseno y distancia euclídea. Muestra que los pares del mismo tema quedan claramente por encima de los de temas distintos (coseno medio ≈ 0,86 frente a ≈ 0,69). |
| [`lab1-1.py`](lab1-1.py) | Reutiliza las frases de `lab1.py` y pide el embedding con 3072, 1536, 768, 256, 128 y 64 dimensiones (`output_dimensionality`). Mide qué se pierde frente a 3072: error del coseno, correlación de orden (Spearman), acierto del vecino más cercano y separación entre temas. Resultado de referencia: hasta 768 dimensiones casi no se pierde (Spearman 0,97 con un 75 % menos de memoria); por debajo de 256 el ranking se desordena. |

## Conceptos

- **Norma:** longitud del vector. Los embeddings de 3072 dimensiones salen con norma 1, así que producto escalar y coseno coinciden. Los recortados no, y `lab1-1.py` los normaliza.
- **Más dimensiones ≠ mucho más precisión:** hay rendimientos decrecientes (entrenamiento Matryoshka). Con 10 frases fáciles la pérdida real se nota poco.

## Ejecución

Requiere Python 3.10+, `numpy` y el SDK `google-genai` (`pip install numpy google-genai`; `google-genai` no está en el `requirements.txt` de la raíz) y credenciales de GCP:

```bash
gcloud auth application-default login
cd almacenamiento-nosql/clase2
python3 models.py
python3 lab1.py
python3 lab1-1.py     # importa lab1.py: ejecútalo desde esta carpeta
```
