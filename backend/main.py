from fastapi import FastAPI
from chat import router as chat_router
from documents import router as documents_router

app = FastAPI(title="ResearchMate")

app.include_router(chat_router)
app.include_router(documents_router)


@app.get("/health")
def health():
    return {"status": "ok"}