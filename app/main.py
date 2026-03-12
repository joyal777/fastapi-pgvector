from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import numpy as np
import os
from dotenv import load_dotenv

from database import get_db, engine
from models import Base, Document
import schemas

load_dotenv()

# REMOVE: openai.api_key = os.getenv("OPENAI_API_KEY")

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Vector Search API", version="1.0.0")

def get_embedding(text: str) -> list:
    """
    Generate a simple random embedding for demo purposes.
    In production, replace with actual embedding model.
    """
    # Create a deterministic but simple embedding based on text length
    # This is JUST for testing - NOT for real similarity search!
    np.random.seed(hash(text) % 2**32)
    return np.random.randn(1536).tolist()  # Random 1536-dim vector

@app.post("/ingest", response_model=schemas.DocumentResponse)
async def ingest_document(
    document: schemas.DocumentCreate,
    db: Session = Depends(get_db)
):
    """Store a document with its embedding"""
    
    # Generate embedding 
    embedding = get_embedding(document.content)
    
    # Create document - note doc_metadata instead of metadata
    db_document = Document(
        content=document.content,
        embedding=embedding,
        doc_metadata=document.doc_metadata  # Changed
    )
    
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    
    return db_document

@app.post("/search", response_model=schemas.SearchResponse)
async def search_documents(
    search: schemas.SearchQuery,
    db: Session = Depends(get_db)
):
    """Search for similar documents using vector similarity"""
    
    # Generate embedding for query
    query_embedding = get_embedding(search.query)
    
    # Perform vector similarity search - note doc_metadata
    results = db.query(
        Document.id,
        Document.content,
        Document.doc_metadata,  # Changed
        Document.embedding.cosine_distance(query_embedding).label('distance')
    ).order_by(
        Document.embedding.cosine_distance(query_embedding)
    ).limit(search.k).all()
    
    hits = [
        schemas.SearchResult(
            id=r.id,
            content=r.content,
            distance=float(r.distance),
            doc_metadata=r.doc_metadata  # Changed
        )
        for r in results
    ]
    
    return schemas.SearchResponse(hits=hits)
# Rest of the endpoints remain the same
@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/")
async def root():
    return {
        "message": "Vector Search API (Random Embeddings - Demo Only)",
        "docs": "/docs",
        "endpoints": ["/ingest", "/search", "/health"]
    }