import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

print("Gemini initialized successfully!")

try:

    response_stream = client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents="Explain how AI can help an online saree business."
    )

    print("\nGemini Response:\n")

    for chunk in response_stream:

        if chunk.text:
            print(chunk.text, end="", flush=True)

    print("\n")

except Exception as error:
    print("API Error:", error)

finally:
    client.close()