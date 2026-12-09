from google import genai

PROJECT = "edem-108"

# Modelos de embeddings y la región desde la que se usan
embeddings = {
    "gemini-embedding-001": "europe-west1",
    "gemini-embedding-2": "global",
}

# Modelos de generación (LLM). gemini-3.5-flash solo está disponible en "global"
generativos = {
    "gemini-3.5-flash": "global",
}

for modelo, region in embeddings.items():
    client = genai.Client(vertexai=True, project=PROJECT, location=region)
    respuesta = client.models.embed_content(
        model=modelo,
        contents="Esta es una prueba de embeddings.",
    )
    vector = respuesta.embeddings[0].values
    print(f"{modelo} ({region}): acceso correcto; {len(vector)} dimensiones")

for modelo, region in generativos.items():
    client = genai.Client(vertexai=True, project=PROJECT, location=region)
    respuesta = client.models.generate_content(
        model=modelo,
        contents="Responde solo con la palabra: ok",
    )
    print(f"{modelo} ({region}): acceso correcto; respuesta = {respuesta.text.strip()!r}")
