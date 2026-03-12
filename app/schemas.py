from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class DocumentCreate(BaseModel):
    content: str
    doc_metadata: Optional[Dict[str, Any]] = {}  # Changed

class DocumentResponse(BaseModel):
    id: int
    content: str
    doc_metadata: Optional[Dict[str, Any]] = {}  # Changed
    created_at: datetime

    class Config:
        from_attributes = True

class SearchQuery(BaseModel):
    query: str
    k: int = 5

class SearchResult(BaseModel):
    id: int
    content: str
    distance: float
    doc_metadata: Optional[Dict[str, Any]] = {}  # Changed

class SearchResponse(BaseModel):
    hits: List[SearchResult]

class UserCreate(BaseModel):
    username: str
    email: str
    full_name: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: Optional[str] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class PostCreate(BaseModel):
    title: str
    content: str
    user_id: int
    metadata: Optional[Dict[str, Any]] = {}

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    user_id: int
    post_metadata: Optional[Dict[str, Any]] = {}
    created_at: datetime

    class Config:
        from_attributes = True
