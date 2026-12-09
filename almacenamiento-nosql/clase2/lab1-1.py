"""
Lab 1-1 (clase 2): ¿cuánta precisión se pierde al reducir las dimensiones del embedding?

gemini-embedding-001 devuelve 3072 dimensiones por defecto, pero admite pedir menos con
`output_dimensionality` (entrenamiento Matryoshka: lo importante va en las primeras dimensiones).
Aquí embebemos las mismas 10 frases de lab1.py con varias dimensiones y medimos qué se
pierde respecto a la referencia de 3072, con tres métricas:

  1. Error del coseno: diferencia media (en valor absoluto) del coseno de cada par vs 3072.
  2. Correlación de orden (Spearman): ¿los 45 pares siguen ordenados igual que con 3072?
     1.0 = mismo orden; baja si el ranking de "qué se parece más a qué" se desordena.
  3. Acierto de tema (1-NN): ¿la frase más cercana a cada una es de su mismo tema?
     Es lo que importa en un buscador: que el primer resultado sea el correcto.

Requisitos: igual que lab1.py. Ejecución: python3 lab1-1.py
"""
from itertools import combinations

import numpy as np
from google.genai import types

# Reutilizamos cliente, frases, temas y similitud de lab1.py (el bloque main de lab1 no se ejecuta).
from lab1 import FRASES, MODELO, TEMA, client, similitud_coseno

REFERENCIA = 3072
DIMENSIONES = [3072, 1536, 768, 256, 128, 64]


def embeber_dim(textos: list[str], dim: int) -> np.ndarray:
    """Embeddings con `dim` dimensiones, normalizados a norma 1.

    Con dim < 3072 el modelo NO devuelve vectores de norma 1, así que los normalizamos
    nosotros: dividir entre la norma deja solo la dirección, que es lo que compara el coseno.
    """
    r = client.models.embed_content(
        model=MODELO,
        contents=textos,
        config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY", output_dimensionality=dim),
    )
    v = np.array([e.values for e in r.embeddings])
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def cosenos_por_par(vectores: dict) -> np.ndarray:
    """Coseno de los 45 pares, siempre en el mismo orden (para poder compararlos entre dimensiones)."""
    return np.array([similitud_coseno(vectores[x], vectores[y]) for x, y in combinations(FRASES, 2)])


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    """Correlación de Spearman = correlación de Pearson entre los rangos (posiciones en el orden)."""
    ra, rb = a.argsort().argsort(), b.argsort().argsort()
    return float(np.corrcoef(ra, rb)[0, 1])


def acierto_tema(vectores: dict) -> float:
    """% de frases cuyo vecino más cercano es de su mismo tema (se excluye 'I', único de su tema)."""
    claves = [k for k in FRASES if sum(TEMA[k] == TEMA[j] for j in FRASES) > 1]
    aciertos = 0
    for k in claves:
        vecino = max((j for j in FRASES if j != k), key=lambda j: similitud_coseno(vectores[k], vectores[j]))
        aciertos += TEMA[vecino] == TEMA[k]
    return aciertos / len(claves)


def separacion(vectores: dict) -> float:
    """Coseno medio entre frases del mismo tema menos el de temas distintos (más = mejor separados)."""
    mismo, distinto = [], []
    for x, y in combinations(FRASES, 2):
        (mismo if TEMA[x] == TEMA[y] else distinto).append(similitud_coseno(vectores[x], vectores[y]))
    return float(np.mean(mismo) - np.mean(distinto))


if __name__ == "__main__":
    textos = list(FRASES.values())
    por_dim = {d: dict(zip(FRASES, embeber_dim(textos, d))) for d in DIMENSIONES}
    ref = cosenos_por_par(por_dim[REFERENCIA])

    print(f"Referencia: {REFERENCIA} dimensiones | {len(FRASES)} frases | {len(ref)} pares\n")
    print(f"{'dims':>5}{'bytes/vec':>11}{'ahorro':>8}{'error coseno':>14}{'Spearman':>10}"
          f"{'acierto 1-NN':>14}{'separación':>12}")
    for d in DIMENSIONES:
        c = cosenos_por_par(por_dim[d])
        print(f"{d:>5}{d * 4:>11}{1 - d / REFERENCIA:>8.0%}{np.mean(np.abs(c - ref)):>14.4f}"
              f"{spearman(c, ref):>10.3f}{acierto_tema(por_dim[d]):>14.0%}{separacion(por_dim[d]):>12.4f}")

    print("\nCómo leerlo:")
    print("  - bytes/vec: float32 (4 bytes por dimensión); ahorro: memoria que se libera vs 3072.")
    print("  - error coseno: cuánto se desvía el coseno de cada par respecto a 3072 (0 = igual).")
    print("  - Spearman y acierto 1-NN: si siguen en 1.0 / 100% no se pierde utilidad en este conjunto.")
    print("  - Con 10 frases fáciles la pérdida real se nota poco; en miles de documentos se nota más.")
