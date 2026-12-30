import os
import secrets

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

bearer = HTTPBearer(auto_error=False)


def require_key(creds: HTTPAuthorizationCredentials | None = Depends(bearer)):
    key = os.getenv("ACCESS_KEY")
    if not key or not creds or not secrets.compare_digest(
        creds.credentials.encode(), key.encode()
    ):
        raise HTTPException(401, "Invalid or missing access key")