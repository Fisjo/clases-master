"""
Lab 1 (clase 2): del texto al embedding y comparación de similitudes.

Pipeline que se ve en este script:

    texto --(1. chunking)--> trozos --(2. tokenización)--> tokens --(3. embedding)--> vector
                                                                                     |
                                              (4. métricas) producto escalar, coseno, euclídea

Requisitos: pip install google-genai numpy  y  gcloud auth application-default login
Ejecución:  python3 similitudes.py
"""
from itertools import combinations

import numpy as np
from google import genai
from google.genai import types

PROJECT = "edem-108"
REGION = "europe-west1"
MODELO = "gemini-embedding-001"

client = genai.Client(vertexai=True, project=PROJECT, location=REGION)

# 10 frases en 4 temas. Dentro de un tema hay frases MUY similares (misma idea, otras palabras)
# o solo PARECIDAS (mismo tema, otra idea); entre temas no hay relación.
# Si el embedding captura SIGNIFICADO (no palabras), el orden de similitud debe seguir esa estructura.
FRASES = {
    # tema mascotas
    "A": "El perro corre por el parque.",
    "B": "Un can pasea por el jardín.",              # muy similar a A
    "D": "Mi mascota sale a correr al aire libre.",  # parecida a A y B
    "H": "El cachorro juega con la pelota en la hierba.",  # parecida a A, B y D
    # tema economía
    "C": "La bolsa cae por el miedo a la inflación.",
    "E": "El mercado de valores se desploma por la inflación.",  # muy similar a C
    "F": "Los inversores temen una recesión y venden acciones.",  # parecida a C y E
    # tema cocina
    "G": "Hoy cocino una paella con arroz y verduras.",
    "J": "Una receta de arroz con marisco para la cena.",  # parecida a G
    # tema deporte (sin relación con los demás)
    "I": "El equipo marcó dos goles en el último minuto.",
}
TEMA = {"A": "mascotas", "B": "mascotas", "D": "mascotas", "H": "mascotas",
        "C": "economía", "E": "economía", "F": "economía",
        "G": "cocina", "J": "cocina", "I": "deporte"}


# --------------------------------------------------------------------------- 1. CHUNKING
def chunking(texto: str, tam: int = 8, solape: int = 2) -> list[str]:
    """Parte un texto largo en trozos de `tam` palabras que se solapan `solape` palabras.

    Por qué: los modelos tienen un límite de tokens por entrada, y un vector de un texto
    enorme "diluye" el significado. En RAG se trocea, se hace embedding de cada trozo y se
    busca el trozo más parecido a la pregunta. El solape evita cortar una idea a la mitad.
    (Aquí cortamos por palabras por simplicidad; en real se corta por frases, párrafos o tokens.)
    """
    palabras = texto.split()
    paso = tam - solape
    return [" ".join(palabras[i:i + tam]) for i in range(0, len(palabras), paso)]


# --------------------------------------------------------------------------- 2. TOKENIZACIÓN
def tokenizar(texto: str) -> int:
    """Devuelve cuántos tokens usa el texto para el modelo.

    Un token es la unidad que "ve" el modelo: no es una palabra, sino un fragmento
    (palabra entera, sílaba, signo...). "inflación" puede ser 1 o 2 tokens según el vocabulario.
    El número de tokens es lo que limita la entrada y lo que se factura.
    """
    try:
        return client.models.count_tokens(model=MODELO, contents=texto).total_tokens
    except Exception:
        # shortcut: si el modelo no admite count_tokens, estimamos con palabras (solo orientativo)
        return len(texto.split())


# --------------------------------------------------------------------------- 3. EMBEDDING
def embeber(textos: list[str]) -> np.ndarray:
    """Convierte cada texto en un vector de números (3072 dimensiones por defecto).

    El vector sitúa el texto en un espacio donde textos de significado parecido quedan cerca.
    task_type=SEMANTIC_SIMILARITY optimiza el vector para comparar textos entre sí
    (para buscadores hay otros, como RETRIEVAL_QUERY / RETRIEVAL_DOCUMENT).
    """
    r = client.models.embed_content(
        model=MODELO,
        contents=textos,
        config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY"),
    )
    return np.array([e.values for e in r.embeddings])


# --------------------------------------------------------------------------- 4. MÉTRICAS
def producto_escalar(a, b):
    """Suma de a_i * b_i. Mezcla ángulo y longitud: mayor = más parecidos (si los vectores son
    de longitud 1, coincide con el coseno)."""
    return float(np.dot(a, b))


def similitud_coseno(a, b):
    """Coseno del ángulo entre vectores: producto escalar / (|a|·|b|).
    1 = misma dirección (mismo significado), 0 = sin relación, -1 = opuestos.
    Ignora la longitud del vector: solo importa hacia dónde apunta."""
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def distancia_coseno(a, b):
    """1 - similitud coseno. Ahora MENOR = más parecidos (0 = idénticos)."""
    return 1 - similitud_coseno(a, b)


def distancia_euclidea(a, b):
    """Distancia en línea recta entre las puntas de los vectores. MENOR = más parecidos."""
    return float(np.linalg.norm(a - b))


if __name__ == "__main__":
    # ---- Chunking: se ve con un texto largo (las 3 frases juntas)
    print("=== 1. CHUNKING (trozos de 8 palabras, solape de 2) ===")
    texto_largo = " ".join(FRASES.values())
    for i, trozo in enumerate(chunking(texto_largo)):
        print(f"  chunk {i}: {trozo!r}")

    # ---- Tokenización
    print("\n=== 2. TOKENIZACIÓN ===")
    for k, f in FRASES.items():
        print(f"  {k}: {len(f.split()):2d} palabras -> {tokenizar(f):2d} tokens | {f}")

    # ---- Embedding
    print("\n=== 3. EMBEDDING ===")
    vectores = dict(zip(FRASES, embeber(list(FRASES.values()))))
    for k, v in vectores.items():
        print(f"  {k}: vector de {v.shape[0]} dimensiones, norma = {np.linalg.norm(v):.4f}, "
              f"primeros valores = {np.round(v[:4], 4)}")
    print("  (norma ≈ 1 => vectores normalizados: producto escalar y coseno darán casi lo mismo)")

    # ---- Comparativa de todos los pares (n*(n-1)/2 = 45), ordenados de más a menos parecidos
    print("\n=== 4. COMPARATIVA (ordenada por similitud coseno) ===")
    print(f"  {'par':<5}{'escalar':>9}{'coseno':>9}{'d.coseno':>10}{'d.euclídea':>12}  relación")
    pares = sorted(combinations(FRASES, 2),
                   key=lambda p: similitud_coseno(vectores[p[0]], vectores[p[1]]), reverse=True)
    medias = {"mismo tema": [], "distinto tema": []}
    for x, y in pares:
        a, b = vectores[x], vectores[y]
        mismo = TEMA[x] == TEMA[y]
        medias["mismo tema" if mismo else "distinto tema"].append(similitud_coseno(a, b))
        print(f"  {x}-{y:<3}{producto_escalar(a, b):>9.4f}{similitud_coseno(a, b):>9.4f}"
              f"{distancia_coseno(a, b):>10.4f}{distancia_euclidea(a, b):>12.4f}  "
              f"{'mismo tema (' + TEMA[x] + ')' if mismo else TEMA[x] + ' / ' + TEMA[y]}")

    print("\n  Coseno medio:")
    for k, v in medias.items():
        print(f"    {k:<14}{np.mean(v):.4f}  ({len(v)} pares)")
    print("  Lo esperado: todos los pares del mismo tema por encima de los de temas distintos.")
    print("  Dentro de un tema el orden no es perfecto (A-D supera a A-B): el modelo no sigue nuestra")
    print("  etiqueta 'muy similar/parecida', solo el significado. Compara significado, no palabras.")
