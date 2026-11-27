import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key)

# System instruction
system_instruction = """
You are a helpful customer support assistant
for Sarees by Siva.

Remember the customer's requirements from
the conversation history.

Use simple and friendly English.
Never invent product prices or stock availability.
"""

# Conversation history
conversation_history = []

def chat_with_gemini(user_message):

    # Add current user message
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message)]
        )
    )

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=conversation_history,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.7,
            max_output_tokens=300
        )
    )

    # Save assistant response
    conversation_history.append(response.candidates[0].content)

    return response.text


try:

    while True:

        user_message = input("\nCustomer: ")

        if user_message.lower() == "exit":
            break

        answer = chat_with_gemini(user_message)

        print("\nAI:", answer)

finally:
    client.close()