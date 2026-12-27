import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from answer import answer
from db import get_connection

router = APIRouter()

class Question(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=1, max_length=1000)

@router.post("/api/v1/chat")
def chat(body: Question):
    try:
        with get_connection() as conn:
            reply, sources = answer(conn, body.question)
    except httpx.TimeoutException:
        raise HTTPException(504, "The model took too long")
    except httpx.HTTPStatusError as e:
        code = 429 if e.response.status_code == 429 else 502
        raise HTTPException(code, "The model request failed")
    return {"answer": reply,
            "citations": [{"id": f"S{i}", "filename": name, "page": page}
                          for i, name, page in sources]}