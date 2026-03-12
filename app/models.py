from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from pgvector.sqlalchemy import Vector
from datetime import datetime
from database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    embedding = Column(Vector(1536))  # Use 384 if using HuggingFace
    doc_metadata = Column(JSONB, default={})  # Changed from 'metadata'
    created_at = Column(DateTime, default=datetime.utcnow)