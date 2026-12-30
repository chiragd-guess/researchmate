import pymupdf
import pytest

from fastapi.testclient import TestClient
from unittest.mock import MagicMock

from main import app
import documents

client = TestClient(app) # Test client for FastAPI application


def make_pdf(text="Research paper content", pages=1):
    # Generate a PDF for testing
    with pymupdf.open() as doc:
        for _ in range(pages):
            page = doc.new_page()
            if text:
                page.insert_text((72, 72), text)

        return doc.tobytes()


def upload(data):
    # Send a multipart PDF upload request
    return client.post(
        "/api/v1/documents",
        files={"file": ("paper.pdf", data, "application/pdf")}
    )


def test_successful_upload(monkeypatch):
    # Replace database operations with mocks
    monkeypatch.setattr(
        documents, "get_connection", MagicMock()
    )
    monkeypatch.setattr(
        documents, "save_document", lambda *args: "test-id"
    )

    response = upload(make_pdf()) # Upload a valid PDF and check the response

    assert response.status_code == 201 # Created
    assert response.json()["id"] == "test-id"
    assert response.json()["filename"] == "paper.pdf"


def test_duplicate_upload(monkeypatch):
    monkeypatch.setattr(
        documents, "get_connection", MagicMock()
    )
    monkeypatch.setattr(
        documents, "save_document", lambda *args: None
    )

    response = upload(make_pdf())

    assert response.status_code == 409 # Conflict due to duplicate document


def test_invalid_pdf():
    response = upload(b"This is not a PDF")

    assert response.status_code == 400 # Bad Request due to invalid PDF


def test_oversized_file():
    data = b"x" * (documents.MAX_FILE_SIZE + 1)
    response = upload(data)

    assert response.status_code == 413 # Payload Too Large


def test_too_many_pages():
    response = upload(make_pdf(pages=31))

    assert response.status_code == 422 # Unprocessable Entity due to exceeding page limit


def test_empty_pdf():
    response = upload(make_pdf(text=""))

    assert response.status_code == 422 # Unprocessable Entity due to no extractable text