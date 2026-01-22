import os
from dotenv import load_dotenv

load_dotenv()
#
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#
# MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")