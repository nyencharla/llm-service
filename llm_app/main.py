from fastapi import FastAPI
from llm_app.schemas import (
    ChatRequest, ChatResponse,
    SummarizeRequest, EmbedRequest
)
from llm_app import llm

app = FastAPI(title="LLM Service", version="1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    result = llm.chat(req.messages)
    return ChatResponse(response=result)

@app.post("/summarize")
def summarize_endpoint(req: SummarizeRequest):
    return {"summary": llm.summarize(req.text)}

@app.post("/embed")
def embed_endpoint(req: EmbedRequest):
    return {"embedding": llm.embed(req.text)}