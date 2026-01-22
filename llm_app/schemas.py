from pydantic import BaseModel
from typing import List

class ChatRequest(BaseModel):
    messages: List[str]

class ChatResponse(BaseModel):
    response: str

class SummarizeRequest(BaseModel):
    text: str

class EmbedRequest(BaseModel):
    text: str