-- Enable pgvector extension 
CREATE EXTENSION IF NOT EXISTS vector;

-- Create documents table with 'doc_metadata' instead of 'metadata'
CREATE TABLE IF NOT EXISTS documents (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    embedding vector(1536),  -- Change to 384 if using HuggingFace
    doc_metadata JSONB,  -- Changed from 'metadata'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index for fast similarity search
CREATE INDEX IF NOT EXISTS documents_embedding_idx 
    ON documents 
    USING ivfflat (embedding vector_cosine_ops);