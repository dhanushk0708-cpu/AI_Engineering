import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

# System Instructions
system_instruction = """
You are a professional customer support assistant
for Sarees by Siva.

Your responsibilities:
1. Help customers with saree-related questions.
2. Use simple and friendly English.
3. Be polite and professional.
4. Never invent product prices or stock availability.
5. If you don't know something, say so honestly.
"""

# User Prompt
user_prompt = """
I need a red silk saree for a wedding.
My budget is 5000 rupees.
Can you help me?
"""

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.7,
            max_output_tokens=300
        )
    )

    print("\nAssistant Response:")
    print(response.text)

    print("\nToken Usage:")
    print(response.usage_metadata)

except Exception as error:
    print("API Error:", error)

finally:
    client.close()