-- Database schema for Customer Service Agent knowledge base

-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Documents table with vector embeddings
CREATE TABLE IF NOT EXISTS documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content TEXT NOT NULL,
    embedding vector(1024),  -- Titan Embed Text v2 produces 1024-dim vectors
    metadata JSONB NOT NULL DEFAULT '{}',
    source_document TEXT NOT NULL,
    section TEXT,
    division TEXT NOT NULL,
    document_type TEXT NOT NULL,
    ingestion_date TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Create vector similarity index (HNSW for fast approximate search)
CREATE INDEX IF NOT EXISTS documents_embedding_idx
ON documents
USING hnsw (embedding vector_cosine_ops);

-- Create indexes for metadata filtering
CREATE INDEX IF NOT EXISTS documents_division_idx ON documents (division);
CREATE INDEX IF NOT EXISTS documents_document_type_idx ON documents (document_type);
CREATE INDEX IF NOT EXISTS documents_source_document_idx ON documents (source_document);

-- Create GIN index for JSONB metadata queries
CREATE INDEX IF NOT EXISTS documents_metadata_idx ON documents USING gin (metadata);

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger to auto-update updated_at
CREATE TRIGGER update_documents_updated_at
BEFORE UPDATE ON documents
FOR EACH ROW
EXECUTE FUNCTION update_updated_at_column();

-- Sample view for querying with similarity
-- Usage: SELECT * FROM document_search('query text here', 20, 0.75);
CREATE OR REPLACE FUNCTION document_search(
    query_embedding vector(1024),
    top_k INT DEFAULT 20,
    similarity_threshold FLOAT DEFAULT 0.75
)
RETURNS TABLE (
    id UUID,
    content TEXT,
    similarity FLOAT,
    metadata JSONB,
    source_document TEXT,
    section TEXT,
    division TEXT,
    document_type TEXT
) AS $$
BEGIN
    RETURN QUERY
    SELECT
        d.id,
        d.content,
        1 - (d.embedding <=> query_embedding) AS similarity,
        d.metadata,
        d.source_document,
        d.section,
        d.division,
        d.document_type
    FROM documents d
    WHERE 1 - (d.embedding <=> query_embedding) >= similarity_threshold
    ORDER BY d.embedding <=> query_embedding
    LIMIT top_k;
END;
$$ LANGUAGE plpgsql;
