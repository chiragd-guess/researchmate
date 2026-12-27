from fastapi import FastAPI
from chat import router

app = FastAPI(title="ResearchMate") # Main application instance
app.include_router(router)

@app.get("/health") # Health check endpoint
def health():
    return {"status": "ok"}
