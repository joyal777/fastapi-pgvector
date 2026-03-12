from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import numpy as np
import os
from dotenv import load_dotenv

from database import get_db, engine
from models import Base, Document, User, Post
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

@app.post("/users", response_model=schemas.UserResponse)
async def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    """Create a new user"""
    db_user = User(
        username=user.username,
        email=user.email,
        full_name=user.full_name
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}", response_model=schemas.UserResponse)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    """Get user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/users", response_model=list[schemas.UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List all users"""
    users = db.query(User).offset(skip).limit(limit).all()
    return users

# NEW: Post endpoints
@app.post("/posts", response_model=schemas.PostResponse)
async def create_post(
    post: schemas.PostCreate,
    db: Session = Depends(get_db)
):
    """Create a new post with embedding"""
    # Generate embedding for post content
    embedding = get_embedding(post.content)
    
    db_post = Post(
        title=post.title,
        content=post.content,
        user_id=post.user_id,
        embedding=embedding,
        post_metadata=post.post_metadata
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@app.get("/posts/{post_id}", response_model=schemas.PostResponse)
async def get_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    """Get post by ID"""
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@app.post("/posts/search", response_model=schemas.SearchResponse)
async def search_posts(
    search: schemas.SearchQuery,
    db: Session = Depends(get_db)
):
    """Search posts using vector similarity"""
    query_embedding = get_embedding(search.query)
    
    results = db.query(
        Post.id,
        Post.title,
        Post.content,
        Post.post_metadata,
        Post.embedding.cosine_distance(query_embedding).label('distance')
    ).order_by(
        Post.embedding.cosine_distance(query_embedding)
    ).limit(search.k).all()
    
    hits = [
        schemas.SearchResult(
            id=r.id,
            content=f"{r.title}: {r.content}",
            distance=float(r.distance),
            doc_metadata=r.post_metadata
        )
        for r in results
    ]
    
    return schemas.SearchResponse(hits=hits)