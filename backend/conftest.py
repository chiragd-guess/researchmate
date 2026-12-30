from auth import require_key
from main import app

app.dependency_overrides[require_key] = lambda: None