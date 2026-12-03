import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash"

system_instruction = """
You are a customer support assistant for Sarees by Siva.
Answer customers in simple and friendly English.
Never invent product prices or stock availability.
"""

user_message = "I need a red silk saree for a wedding under 5000."

# Combine the information we want to estimate
prompt = f"""
{system_instruction}

Customer:
{user_message}
"""
try:
    response = client.models.generate_content(
        model=MODEL,
        contents=user_message,
        config={
            "system_instruction": system_instruction,
            "temperature": 0.5,
            "max_output_tokens": 200
        }
    )

    print("\nAI Response:")
    print(response.text)

    usage = response.usage_metadata

    print("\n--- TOKEN USAGE ---")

    print("Input tokens:", usage.prompt_token_count)
    print("Output tokens:", usage.candidates_token_count)
    print("Thought tokens:", usage.thoughts_token_count)
    print("Total tokens:", usage.total_token_count)

finally:
    client.close()