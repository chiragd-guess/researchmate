import hashlib
import sys
from pathlib import Path

from rag import pages, chunk, embed
from db import get_connection


def save_document(conn, filename: str, data: bytes):
    # Generate a unique fingerprint for the PDF
    sha256 = hashlib.sha256(data).hexdigest()

    # Insert the document, avoiding duplicate files
    row = conn.execute(
        "INSERT INTO documents (filename, sha256) VALUES (%s, %s) "
        "ON CONFLICT DO NOTHING RETURNING id",
        (filename, sha256)
    ).fetchone()

    # Return None if the document already exists
    if not row:
        return None

    # Extract text and split it into page-specific chunks
    items = [
        (n, c)
        for n, text in pages(data)
        for c in chunk(text.replace("\x00", ""))
    ]

    # Generate embeddings for all chunks
    vectors = embed([c for _, c in items])

    # Store each chunk and its embedding
    for (n, c), v in zip(items, vectors):
        conn.execute(
            "INSERT INTO chunks "
            "(document_id, page, content, embedding) "
            "VALUES (%s, %s, %s, %s::vector)",
            (row[0], n, c, str(v))
        )

    return row[0]


def save(conn, path):
    # Preserve the existing command-line interface
    path = Path(path)
    return save_document(conn, path.name, path.read_bytes())

# Search for the most relevant chunks based on the question embedding
def search(conn, question):
    return conn.execute(
        "SELECT d.filename, c.page, c.content FROM chunks c "
        "JOIN documents d ON d.id = c.document_id "
        "ORDER BY c.embedding <=> %s::vector LIMIT 6",
        (str(embed([question])[0]),)
    ).fetchall()


if __name__ == "__main__":
    question, *paths = sys.argv[1:]

    with get_connection() as conn:
        for path in paths:
            save(conn, path)

        for name, page, text in search(conn, question):
            print(f"{name} p.{page}: {text[:150]}\n")