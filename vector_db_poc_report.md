# Vector DB POC Report

## Chosen Database
ChromaDB was selected due to:
- Easy local setup
- No external dependencies
- Good for prototyping

## Workflow
Data → Embeddings → Vector DB → Query → Results

## Embedding Model
SentenceTransformers (all-MiniLM-L6-v2)

## Dataset
- 50 text entries (products + FAQs)

## Query Results

### Query 1:
wireless headphones

Top result:
Noise-cancelling headphones ✔️

### Query 2:
reset password

Top result:
Password reset instructions ✔️

## Observations
- Semantic search works without keyword match
- Lower distance = higher similarity

## Limitations
- Small dataset
- No hybrid search

## Future Work
- Add keyword + vector search
- Add reranking 
## API Output Example

Endpoint:
http://127.0.0.1:8000/search?query=wireless headphones

Response:
- Returns top 5 semantically similar documents
- Includes similarity scores for ranking

Observation:
The API successfully retrieves relevant results and ranks them based on semantic similarity. 
## API Testing

The API was tested using FastAPI Swagger UI.

Example Query:
"wireless headphones"

Results:
1. Bluetooth headphones (Similarity: 0.49)
2. Noise-cancelling headphones (Similarity: 0.49)

Observation:
The system successfully retrieved semantically similar results even without exact keyword matches. Results are ranked based on similarity scores, with higher scores indicating stronger relevance.