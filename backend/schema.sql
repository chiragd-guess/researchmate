CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE documents (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  filename text NOT NULL,
  sha256 text UNIQUE NOT NULL);
CREATE TABLE chunks (
  id bigserial PRIMARY KEY,
  document_id uuid REFERENCES documents(id) ON DELETE CASCADE,
  page int NOT NULL,
  content text NOT NULL,
  embedding vector(384) NOT NULL);