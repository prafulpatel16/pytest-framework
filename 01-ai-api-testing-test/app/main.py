from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import time

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask_llm(req: PromptRequest):
    if not req.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")

    time.sleep(0.3)  # simulate AI latency

    return {
        "request_id": str(uuid.uuid4()),
        "answer": f"This is an AI-generated response for: {req.prompt}",
        "tokens_used": 123
    }

@app.post("/rag/ask")
def ask_rag(req: PromptRequest):
    if not req.prompt.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    return {
        "request_id": str(uuid.uuid4()),
        "answer": "According to the document, the policy effective date is Jan 1, 2024.",
        "sources": [
            {
                "document": "policy.pdf",
                "snippet": "The effective date of this policy is January 1, 2024."
            }
        ]
    }
