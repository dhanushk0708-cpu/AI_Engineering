import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.5-flash"

SYSTEM_INSTRUCTION = """
You are a helpful customer support assistant
for Sarees by Siva.

Rules:
1. Use simple and friendly English.
2. Give clear and helpful answers.
3. Never invent product prices.
4. Never invent stock availability.
5. If you don't know something, admit it.
"""

MODEL_CONFIG = {
    "temperature": 0.5,
    "max_output_tokens": 300
}

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing!")