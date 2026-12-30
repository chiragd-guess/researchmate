from fastapi import FastAPI

from chat import router as chat_router
from documents import router as documents_router

app = FastAPI(title="ResearchMate")

# Register API routes
app.include_router(chat_router) # Chat routes
app.include_router(documents_router) # Document management routes


@app.get("/health") # Health check endpoint
def health():
    return {"status": "ok"}