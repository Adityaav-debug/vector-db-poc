#!/usr/bin/env python3
"""
Script to query vector database.
"""

import chromadb
from sentence_transformers import SentenceTransformer

def query_db():
    print("Loading model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Connecting to ChromaDB...")
    client = chromadb.PersistentClient(path="./db")
    collection = client.get_collection(name="documents")

    # 🔍 Check if data exists
    count = collection.count()
    print(f"Collection count: {count}")

    if count == 0:
        print("❌ Collection is empty. Run ingest_data.py first.")
        return

    # Take user input
    query = input("\nEnter your query: ")

    print("\nGenerating embedding...")
    query_embedding = model.encode([query])

    print("Searching...\n")

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=5
    )

    # 🔍 DEBUG OUTPUT
    print("RAW RESULTS:", results)

    # ✅ Handle empty results safely
    if not results.get("documents") or len(results["documents"][0]) == 0:
        print("\n❌ No results found. Possible issues:")
        print("- Embeddings mismatch")
        print("- Empty DB")
        print("- Wrong collection name")
    else:
        print("\n🔍 Top Results:\n")
        for i, doc in enumerate(results["documents"][0]):
            print(f"{i+1}. {doc}\n")


if __name__ == "__main__":
    query_db()