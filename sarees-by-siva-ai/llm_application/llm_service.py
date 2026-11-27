import time

from google import genai
from google.genai import types, errors

from config import (
    GEMINI_API_KEY,
    MODEL_NAME,
    SYSTEM_INSTRUCTION,
    MODEL_CONFIG
)


class LLMService:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    def generate_response(self, conversation_history):

        max_retries = 3

        for attempt in range(max_retries):

            generated_text = ""

            try:

                response_stream = self.client.models.generate_content_stream(
                    model=MODEL_NAME,
                    contents=conversation_history,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        temperature=MODEL_CONFIG["temperature"],
                        max_output_tokens=MODEL_CONFIG["max_output_tokens"]
                    )
                )

                print("\nAI: ", end="", flush=True)

                for chunk in response_stream:

                    if chunk.text:

                        generated_text += chunk.text

                        print(
                            chunk.text,
                            end="",
                            flush=True
                        )

                print()

                return generated_text

            except errors.APIError as error:

                retryable_codes = [
                    408, 429, 500, 502, 503, 504
                ]

                if error.code not in retryable_codes:
                    raise

                # Avoid retrying after partial output.
                if generated_text:
                    raise

                if attempt == max_retries - 1:
                    raise

                delay = 2 ** attempt

                print(
                    f"\nTemporary API error. "
                    f"Retrying in {delay} seconds..."
                )

                time.sleep(delay)

        raise RuntimeError("Unable to generate AI response.")

    def close(self):

        self.client.close()