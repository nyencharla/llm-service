from llm_app.config import GEMINI_API_KEY, GEMINI_MODEL
from google.generativeai.client import configure
from google.generativeai.embedding import embed_content
from google.generativeai.generative_models import GenerativeModel

configure(api_key=GEMINI_API_KEY)


def chat(messages: list[str]) -> str:
    model = GenerativeModel(GEMINI_MODEL)
    # Joins the list of strings into a single prompt
    response = model.generate_content("\n".join(messages))
    return response.text

def summarize(text: str) -> str:
    return chat([f"Summarize this concisely:\n{text}"])

def embed(text: str) -> list[float]:
    # Google uses 'text-embedding-004' as the standard embedding model
    result = embed_content(
        model="models/text-embedding-004",
        content=text,
        task_type="retrieval_query"
    )
    return result['embedding']
