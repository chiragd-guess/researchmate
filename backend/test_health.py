from fastapi.testclient import TestClient
from main import app

client = TestClient(app)    # Test client for making requests to the FastAPI application


def test_health():      # Test function for the health check endpoint
    response = client.get("/health")    # Make a GET request to the /health endpoint

    assert response.status_code == 200  # Assert that the response status code is 200 (OK)
    assert response.json() == {"status": "ok"} # Assert that the response JSON matches the expected output
