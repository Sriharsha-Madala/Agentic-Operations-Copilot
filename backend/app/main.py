from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.agents.router import classify

app = FastAPI(title="Enterprise Operations Copilot", version="0.0.1")


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=4000)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        route = classify(request.query)
    except Exception:
        raise HTTPException(503, "LLM classification unavailable") from None
    messages = {
        "DOCUMENT": "Document request recognized. RAG is not implemented yet.",
        "DATABASE": "Database request recognized. SQL agent is not implemented yet.",
        "UNKNOWN": "This request is outside the current application scope.",
    }
    return {"intent": route.intent, "answer": messages[route.intent],
            "sources": [], "agents_used": ["router"]}
