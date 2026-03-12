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