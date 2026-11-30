# What is Prompt Engineering?
# Prompt Engineering is the process of designing and improving instructions given to an LLM to obtain useful, relevant and appropriately formatted outputs.
# Role:
# You are a saree shopping assistant.

# Task:
# Recommend a suitable saree.

# Context:
# The customer is attending a traditional wedding.
# She prefers silk sarees and has a budget of ₹5,000.

# Constraints:
# Do not invent product prices or stock availability.

# Output:
# Explain the recommended saree type,
# why it is suitable, and a styling suggestion.

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

system_instruction = """
You are an experienced saree shopping assistant
for Sarees by Siva.

Your responsibilities:
- Understand customer requirements.
- Recommend suitable saree categories.
- Explain recommendations clearly.

Rules:
- Use simple English.
- Never invent product prices.
- Never invent stock availability.
- Ask questions if important information is missing.
"""

user_prompt = """
I need a saree for my sister's wedding.

My budget is 5000 rupees.
I prefer traditional designs.
"""

try:

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.5,
            max_output_tokens=300
        )
    )

    print("\nAI RESPONSE:\n")
    print(response.text)

finally:
    client.close()