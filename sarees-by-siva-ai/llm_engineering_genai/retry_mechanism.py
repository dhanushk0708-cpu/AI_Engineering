import os
import time
import random

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

MAX_RETRIES = 3
INITIAL_DELAY = 1

def generate_response(prompt):

    for attempt in range(MAX_RETRIES):

        try:

            print(f"\nRequest attempt: {attempt + 1}")

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

            return response.text

        except errors.APIError as error:

            print("API Error:", error.code)

            retryable_codes = [408, 429, 500, 502, 503, 504]

            if error.code not in retryable_codes:
                print("This error should not be retried.")
                raise

            if attempt == MAX_RETRIES - 1:
                print("Maximum retries reached.")
                raise

            delay = INITIAL_DELAY * (2 ** attempt)

            # Add random jitter
            delay += random.uniform(0, 0.5)

            print(f"Retrying in {delay:.2f} seconds...")

            time.sleep(delay)

    raise RuntimeError("Unable to generate response.")


try:

    answer = generate_response(
        "Explain Generative AI in simple English."
    )

    print("\nGemini Response:")
    print(answer)

except errors.APIError as error:

    print("\nGemini request failed after retries.")
    print("Status:", error.code)
    print("Message:", error.message)

except Exception as error:

    print("\nUnexpected Error:", error)

finally:

    client.close()