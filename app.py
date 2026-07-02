from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from services.recommendation_service import recommend

app = FastAPI(
    title="SHL Assessment Recommendation API",
    version="1.0"
)


# -----------------------------
# Request Models
# -----------------------------

class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


# -----------------------------
# Health Endpoint
# -----------------------------

@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# -----------------------------
# Chat Endpoint
# -----------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    messages = []

    for m in request.messages:

        messages.append({

            "role": m.role,

            "content": m.content

        })

    return recommend(messages)