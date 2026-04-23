-- Enable extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Table
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    content TEXT,
    tsv tsvector,
    embedding vector(1536)
);

-- Indexes
CREATE INDEX tsv_idx ON documents USING GIN(tsv);
CREATE INDEX embedding_idx ON documents USING ivfflat (embedding vector_cosine_ops);

-- Update tsvector
UPDATE documents SET tsv = to_tsvector('english', content);