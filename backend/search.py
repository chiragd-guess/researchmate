import hashlib
import sys
from rag import pages, chunk, embed
from db import get_connection # import the get_connection function from the db module to establish a database connection


def save(conn, path):
    data = open(path, "rb").read()
    row = conn.execute(
        "INSERT INTO documents (filename, sha256) VALUES (%s, %s) "
        "ON CONFLICT DO NOTHING RETURNING id",
        (path.split("/")[-1], hashlib.sha256(data).hexdigest())).fetchone()
    if not row:
        return  # already saved
    items = [(n, c) for n, text in pages(data) for c in chunk(text.replace("\x00", ""))]
    for (n, c), v in zip(items, embed([c for _, c in items])):
        conn.execute(
            "INSERT INTO chunks (document_id, page, content, embedding) "
            "VALUES (%s, %s, %s, %s::vector)", (row[0], n, c, str(v)))

def search(conn, question):
    return conn.execute(
        "SELECT d.filename, c.page, c.content FROM chunks c "
        "JOIN documents d ON d.id = c.document_id "
        "ORDER BY c.embedding <=> %s::vector LIMIT 6",
        (str(embed([question])[0]),)).fetchall()

if __name__ == "__main__":
    question, *paths = sys.argv[1:]
    with get_connection() as conn:  # establish a database connection using the get_connection function
        for path in paths:
            save(conn, path)
        for name, page, text in search(conn, question):
            print(f"{name} p.{page}: {text[:150]}\n")