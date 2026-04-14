#!/usr/bin/env python3
"""
Script to ingest data into vector database.
"""

import chromadb
import pandas as pd
import numpy as np

def ingest_data():
    """Ingest documents and embeddings into ChromaDB."""

    print("Initializing ChromaDB...")
    client = chromadb.PersistentClient(path="./db")

    # ✅ Proper error handling (no bare except)
    try:
        client.delete_collection(name="documents")
        print("Old collection deleted.")
    except Exception as e:
        print("No existing collection found. Creating new one.")

    # ✅ Create collection
    collection = client.get_or_create_collection(name="documents")

    print("Loading data...")
    df = pd.read_csv("data/sample_documents.csv")
    embeddings = np.load("data/embeddings.npy")

    print(f"Loaded {len(df)} documents")
    print(f"Embedding shape: {embeddings.shape}")

    print("Ingesting into vector DB...")

    collection.add(
        embeddings=embeddings.tolist(),
        documents=df['text'].tolist(),
        ids=[str(doc_id) for doc_id in df['id'].tolist()],
        metadatas=[{"source": "sample_data"} for _ in range(len(df))]
    )

    print(f"✅ Successfully ingested {len(df)} documents into ChromaDB.")

if __name__ == "__main__":
    ingest_data()