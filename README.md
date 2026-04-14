# Vector Database POC

This project demonstrates a Proof of Concept (POC) for using vector databases for similarity search on text documents.

## Project Structure

- `data/`: Contains sample documents and generated embeddings
- `scripts/`: Python scripts for data generation, embedding, ingestion, and querying
- `db/`: Local storage for vector database (ChromaDB)
- `requirements.txt`: Python dependencies
- `README.md`: This file
- `vector_db_poc_report.md`: POC report and findings

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate sample data:
   ```bash
   python scripts/generate_data.py
   ```

3. Generate embeddings:
   ```bash
   python scripts/embed_data.py
   ```

4. Ingest data into vector database:
   ```bash
   python scripts/ingest_data.py
   ```

5. Query the database:
   ```bash
   python scripts/query.py
   ```

## Technologies Used

- ChromaDB: Vector database for storing and querying embeddings
- Sentence Transformers: For generating text embeddings
- Pandas: Data manipulation
- NumPy: Numerical operations 
## Run Complete Setup
python run_all.py

## Start API
uvicorn scripts.api:app --reload

## Test API
http://127.0.0.1:8000/search?query=wireless headphones 
## API Output Example

Endpoint:
http://127.0.0.1:8000/search?query=wireless headphones

Response:
- Returns top 5 semantically similar documents
- Includes similarity scores for ranking

Observation:
The API successfully retrieves relevant results and ranks them based on semantic similarity.