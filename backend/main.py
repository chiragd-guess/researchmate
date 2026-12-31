from fastapi import FastAPI
from chat import router as chat_router
from documents import router as documents_router
import os
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware
from auth import require_key
from ratelimit import limit_chat

app = FastAPI(title="ResearchMate")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("CORS_ORIGIN", "http://localhost:5173")],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(chat_router, dependencies=[Depends(require_key), Depends(limit_chat)])
app.include_router(documents_router, dependencies=[Depends(require_key)])


@app.get("/health")
def health():
    return {"status": "ok"}