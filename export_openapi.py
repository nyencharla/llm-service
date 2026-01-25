"""
Script to export OpenAPI schema to a JSON file.
Run this to generate a static openapi.json file from your FastAPI app.
"""
import json
from llm_app.main import app

# Generate OpenAPI schema
openapi_schema = app.openapi()

# Save to file
with open("openapi.json", "w") as f:
    json.dump(openapi_schema, f, indent=2)

print("✅ OpenAPI schema exported to openapi.json")
print(f"📋 Title: {openapi_schema['info']['title']}")
print(f"📦 Version: {openapi_schema['info']['version']}")
print(f"🔗 Endpoints: {len(openapi_schema['paths'])}")
