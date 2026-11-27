import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

try:

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Explain Generative AI in simple English."
    )

    print("\nGemini Response:")
    print(response.text)

except errors.APIError as error:

    print("\nGemini API Error")
    print("Status Code:", error.code)
    print("Message:", error.message)

except Exception as error:

    print("\nUnexpected Error:", error)

finally:

    client.close()