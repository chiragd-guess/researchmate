from fastapi.testclient import TestClient

from auth import require_key
from main import app


def test_missing_key_gets_401(monkeypatch):
    monkeypatch.delitem(app.dependency_overrides, require_key)
    assert TestClient(app).get("/api/v1/documents").status_code == 401