from fastapi import FastAPI
from llm_app.schemas import (
    AgentRequest,
    AgentResponse,
    ChatRequest,
    ChatResponse,
    EmbedRequest,
    SummarizeRequest,
)
from llm_app import agent, llm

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


@app.post("/agent", response_model=AgentResponse)
def agent_endpoint(req: AgentRequest):
    """
    Simple agentic demo: the model picks tools (lookup_fact, add_integers), sees observations,
    then returns a final_answer JSON when done.
    """
    return agent.run_agent(req.goal, max_steps=req.max_steps)