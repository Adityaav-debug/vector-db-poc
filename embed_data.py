#!/usr/bin/env python3
"""
Script to generate embeddings for documents.
"""

from sentence_transformers import SentenceTransformer
import pandas as pd
import numpy as np

def generate_embeddings():
    """Generate embeddings for sample documents."""
    # Load model
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # Load data
    df = pd.read_csv("data/sample_documents.csv")

    # Generate embeddings
    embeddings = model.encode(df['text'].tolist())

    # Save embeddings
    np.save("data/embeddings.npy", embeddings)
    print(f"Generated embeddings for {len(embeddings)} documents.")

if __name__ == "__main__":
    generate_embeddings()