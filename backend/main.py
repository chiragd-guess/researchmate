from fastapi import FastAPI

app = FastAPI(title="ResearchMate") # Main application instance


@app.get("/health") # Health check endpoint
def health():
    return {"status": "ok"}
