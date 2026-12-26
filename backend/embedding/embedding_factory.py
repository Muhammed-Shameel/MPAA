import json
import urllib.request as request
from config.config import ollama_embd_url, ollama_timeout

content = {
    "model" : "embeddinggemma",
    "input" : "Hello world"
}

req = request.Request(
    ollama_embd_url,
    data=json.dumps(content).encode("utf-8"),
    method="POST"
)

with request.urlopen(req, timeout = ollama_timeout) as response:
    status_code = response.status #Status code like 200, 400 and so on.
    data = response.read() # reads the data
    response_text = data.decode("utf-8") # decode back
    result = json.loads(response_text) # convert back json to dict
    embedding = result["embeddings"][0]

    dimensions = len(embedding)
    vector_type = type(embedding)
    first_five = embedding[:5]

    print("Embedding dimensions:", dimensions)
    print("Vector type:", vector_type)
    print("First five values:", first_five)

