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

def test_list_documents(monkeypatch):
    # Mock the database connection factory
    mock_connection = MagicMock()

    # Access the connection returned by get_connection()
    conn = mock_connection.return_value.__enter__.return_value

    # Simulate database query results
    conn.execute.return_value.fetchall.return_value = [ # Simulate two documents in the database
        ("123", "paper.pdf"),
        ("456", "research.pdf")
    ]

    monkeypatch.setattr(
        documents, "get_connection", mock_connection # Mock the database connection factory
    )

    response = client.get("/api/v1/documents") # Send a GET request to list documents

    mock_connection.assert_called_once() # Ensure that the database connection factory was called once
    conn.execute.assert_called_once() # Ensure that the database query was executed once

    assert response.status_code == 200 # Check that the response status code is 200 OK
    assert response.json() == [ # Verify that the response contains the expected document metadata
        {"id": "123", "filename": "paper.pdf"},
        {"id": "456", "filename": "research.pdf"}
    ]


def test_list_documents_empty(monkeypatch): # Test listing documents when the database is empty
    mock_connection = MagicMock()

    conn = mock_connection.return_value.__enter__.return_value # Access the connection returned by get_connection()
    conn.execute.return_value.fetchall.return_value = [] # Simulate no documents in the database

    monkeypatch.setattr(
        documents, "get_connection", mock_connection # Mock the database connection factory
    )

    response = client.get("/api/v1/documents") # Send a GET request to list documents

    conn.execute.assert_called_once() # Ensure the database query was executed

    assert response.status_code == 200 # Check that the response status code is 200 OK
    assert response.json() == [] # Verify that the response contains an empty list, indicating no documents are present

def test_delete_document_success(monkeypatch):
    mock_connection = MagicMock()
    conn = mock_connection.return_value.__enter__.return_value

    conn.execute.return_value.fetchone.return_value = (
        "123e4567-e89b-12d3-a456-426614174000",
    )

    monkeypatch.setattr(
        documents, "get_connection", mock_connection
    )

    response = client.delete(
        "/api/v1/documents/123e4567-e89b-12d3-a456-426614174000"
    )

    assert response.status_code == 204
    assert response.content == b""
    conn.execute.assert_called_once()


def test_delete_document_not_found(monkeypatch):
    mock_connection = MagicMock()
    conn = mock_connection.return_value.__enter__.return_value

    conn.execute.return_value.fetchone.return_value = None

    monkeypatch.setattr(
        documents, "get_connection", mock_connection
    )

    response = client.delete(
        "/api/v1/documents/123e4567-e89b-12d3-a456-426614174000"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Document not found"


def test_delete_document_invalid_id():
    response = client.delete("/api/v1/documents/invalid-id")

    assert response.status_code == 422