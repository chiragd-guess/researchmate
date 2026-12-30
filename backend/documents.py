from uuid import UUID
from pathlib import Path

import pymupdf
from fastapi import APIRouter, File, HTTPException, UploadFile

from db import get_connection
from search import save_document

router = APIRouter() # Document management routes

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_PAGES = 30


@router.post("/api/v1/documents", status_code=201)
def upload_document(file: UploadFile = File(...)): # Upload a PDF document and store it in the database

    # Read at most 10 MB + 1 byte to detect oversized files
    data = file.file.read(MAX_FILE_SIZE + 1)

    if len(data) > MAX_FILE_SIZE:
        raise HTTPException(413, "File exceeds 10 MB")

    # Validate that the uploaded file is a readable PDF
    try:
        with pymupdf.open(stream=data, filetype="pdf") as doc:

            if not doc.is_pdf or doc.needs_pass:
                raise HTTPException(400, "Invalid or encrypted PDF")

            if doc.page_count > MAX_PAGES:
                raise HTTPException(422, "PDF exceeds 30 pages")

            # Reject scanned PDFs without extractable text
            if not any(page.get_text().strip() for page in doc):
                raise HTTPException(422, "PDF contains no extractable text")

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(400, "Invalid PDF file")

    # Extract the filename without its directory path
    filename = Path(file.filename or "document.pdf").name

    # Save the document and its chunks in one transaction
    with get_connection() as conn:
        document_id = save_document(conn, filename, data)

        if document_id is None:
            raise HTTPException(409, "Document already exists")

    return {
        "id": str(document_id),
        "filename": filename
    }

@router.get("/api/v1/documents") # List all uploaded documents with their IDs and filenames
def list_documents():
    # Retrieve document metadata from PostgreSQL
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, filename FROM documents ORDER BY filename"
        ).fetchall()

    # Convert database rows into JSON-compatible dictionaries
    return [
        {
            "id": str(row[0]),
            "filename": row[1]
        }
        for row in rows
    ]

@router.delete("/api/v1/documents/{document_id}", status_code=204)
def delete_document(document_id: UUID):
    # Delete the document and its associated chunks
    with get_connection() as conn:
        result = conn.execute(
            "DELETE FROM documents WHERE id = %s RETURNING id",
            (document_id,)
        ).fetchone()

        if result is None:
            raise HTTPException(404, "Document not found")