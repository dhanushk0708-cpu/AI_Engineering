import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash"


def generate_response(user_message, task_type):

    configurations = {
        "tracking": {
            "temperature": 0.2,
            "max_output_tokens": 150
        },

        "recommendation": {
            "temperature": 0.5,
            "max_output_tokens": 300
        },

        "caption": {
            "temperature": 0.9,
            "max_output_tokens": 300
        }
    }

    selected_config = configurations.get(task_type)

    if selected_config is None:
        raise ValueError("Unsupported task type!")

    response = client.models.generate_content(
        model=MODEL,
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful AI assistant for Sarees by Siva. "
                "Never invent product prices or stock availability."
            ),
            temperature=selected_config["temperature"],
            max_output_tokens=selected_config["max_output_tokens"]
        )
    )

    return response.text


try:
    answer = generate_response(
        "Suggest a beautiful saree caption for Instagram.",
        "caption"
    )

    print("\nAI Response:")
    print(answer)

finally:
    client.close()