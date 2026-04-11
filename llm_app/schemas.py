from pydantic import BaseModel, Field
from typing import Any, List, Optional

class ChatRequest(BaseModel):
    messages: List[str]

class ChatResponse(BaseModel):
    response: str

class SummarizeRequest(BaseModel):
    text: str

class EmbedRequest(BaseModel):
    text: str


class AgentRequest(BaseModel):
    goal: str
    max_steps: int = Field(default=5, ge=1, le=20)


class AgentResponse(BaseModel):
    goal: str
    steps: list[dict[str, Any]]
    final_answer: str
    note: Optional[str] = None