import requests
from config import GEMINI_API_KEY, GEMINI_MODEL
import google.generativeai as genai

genai.configure(api_key=GEMINI_API_KEY)


def chat(messages: list[str]) -> str:
    model = genai.GenerativeModel(GEMINI_MODEL)
    # Joins the list of strings into a single prompt
    response = model.generate_content("\n".join(messages))
    return response.text

def summarize(text: str) -> str:
    return chat([f"Summarize this concisely:\n{text}"])

def embed(text: str) -> list[float]:
    # Google uses 'text-embedding-004' as the standard embedding model
    result = genai.embed_content(
        model="models/text-embedding-004",
        content=text,
        task_type="retrieval_query"
    )
    return result['embedding']
