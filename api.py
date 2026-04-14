from fastapi import FastAPI
import chromadb
from sentence_transformers import SentenceTransformer

app = FastAPI()

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect DB
client = chromadb.PersistentClient(path="./db")
collection = client.get_collection(name="documents")


@app.get("/")
def home():
    return {"message": "Vector DB API running"}


@app.get("/search")
def search(query: str):
    query_embedding = model.encode([query])

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=5
    )

    response = []
    for i in range(len(results["documents"][0])):
        response.append({
            "document": results["documents"][0][i],
            "similarity": 1 / (1 + results["distances"][0][i])
        })

    return {
        "query": query,
        "results": response
    }