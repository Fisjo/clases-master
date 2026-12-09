from ingestar import es_titulo, trocear

TEXTO = """INFORME
1. Introducción: el mandato
El BCE busca la estabilidad de precios. Su objetivo es una inflación del 2%
a medio plazo. Otra frase más.
2.1. El canal del crédito
Los tipos suben. El crédito se encarece. Las hipotecas también.
"""


def test_titulos():
    assert es_titulo("2.1. El canal del crédito")
    assert not es_titulo("El BCE sube los tipos un 2.5% anual.")
    assert not es_titulo("1. Una frase de lista que acaba en punto.")


def test_chunks_con_titulo_y_sin_perder_texto():
    chunks = trocear(TEXTO, max_chars=60)
    assert all(t.startswith(sec) for sec, t in chunks)
    unido = " ".join(t for _, t in chunks)
    assert "inflación del 2% a medio plazo" in unido        # línea partida, unida
    assert "Las hipotecas también" in unido


def test_solape_y_tamano():
    largo = "1. Sección\n" + " ".join(f"Frase número {i} del texto." for i in range(40))
    chunks = trocear(largo, max_chars=200)
    assert len(chunks) > 3
    assert all(len(t) < 260 for _, t in chunks)
    ultima = chunks[0][1].split(". ")[-1].strip(".")
    assert ultima in chunks[1][1]                            # la última frase de un chunk abre el siguiente
