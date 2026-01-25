# LLM Service

A FastAPI-based service that provides LLM (Large Language Model) capabilities using Google's Gemini API. This service offers chat completions, text summarization, and text embeddings through a RESTful API.

## Features

- **Chat Completions**: Generate conversational responses using Gemini models
- **Text Summarization**: Summarize long text content concisely
- **Text Embeddings**: Generate vector embeddings for text using Google's embedding models
- **Health Check**: Monitor service status
- **OpenAPI Documentation**: Auto-generated API documentation

## Requirements

- Python 3.9 or higher
- Google Gemini API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd llm-service
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

Note: If `requirements.txt` doesn't exist, install the following packages:
```bash
pip install fastapi uvicorn google-generativeai python-dotenv pydantic
```

## Configuration

Create a `.env` file in the project root with the following variables:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

- `GEMINI_API_KEY`: Your Google Gemini API key (required)
- `GEMINI_MODEL`: The Gemini model to use (default: `gemini-2.5-flash`)

## Usage

### Running the Service

Start the development server:

```bash
python llm_app/run.py
```

Or using uvicorn directly:

```bash
uvicorn llm_app.main:app --host 0.0.0.0 --port 8000 --reload
```

The service will be available at `http://localhost:8000`

### API Documentation

Once the service is running, you can access:
- **Interactive API docs (Swagger UI)**: `http://localhost:8000/docs`
- **Alternative API docs (ReDoc)**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

### Export OpenAPI Schema

To export the OpenAPI schema to a JSON file:

```bash
python export_openapi.py
```

This will generate `openapi.json` in the project root.

## API Endpoints

### Health Check

**GET** `/health`

Check if the service is running.

**Response:**
```json
{
  "status": "ok"
}
```

### Chat

**POST** `/chat`

Generate a chat completion response.

**Request Body:**
```json
{
  "messages": ["Hello, how are you?", "What is the weather like?"]
}
```

**Response:**
```json
{
  "response": "I'm doing well, thank you! ..."
}
```

### Summarize

**POST** `/summarize`

Summarize a given text.

**Request Body:**
```json
{
  "text": "Long text content to summarize..."
}
```

**Response:**
```json
{
  "summary": "Concise summary of the text..."
}
```

### Embed

**POST** `/embed`

Generate embeddings for a given text.

**Request Body:**
```json
{
  "text": "Text to generate embeddings for"
}
```

**Response:**
```json
{
  "embedding": [0.123, -0.456, 0.789, ...]
}
```

## Example Usage

### Using cURL

```bash
# Health check
curl http://localhost:8000/health

# Chat
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"messages": ["What is Python?"]}'

# Summarize
curl -X POST http://localhost:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Long article text here..."}'

# Embed
curl -X POST http://localhost:8000/embed \
  -H "Content-Type: application/json" \
  -d '{"text": "Sample text"}'
```

### Using Python

```python
import requests

base_url = "http://localhost:8000"

# Chat
response = requests.post(
    f"{base_url}/chat",
    json={"messages": ["Hello!"]}
)
print(response.json())

# Summarize
response = requests.post(
    f"{base_url}/summarize",
    json={"text": "Long text to summarize..."}
)
print(response.json())

# Embed
response = requests.post(
    f"{base_url}/embed",
    json={"text": "Sample text"}
)
print(response.json())
```

## Development

The project uses:
- **FastAPI** for the web framework
- **Google Generative AI** for LLM capabilities
- **Pydantic** for data validation
- **Uvicorn** as the ASGI server
- **python-dotenv** for environment variable management

## License

[Add your license here]

## Contributing

[Add contributing guidelines here]
