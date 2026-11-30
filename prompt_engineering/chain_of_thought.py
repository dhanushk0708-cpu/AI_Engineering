# What is Chain-of-Thought prompting?

# A technique that encourages an LLM to break complex problems into intermediate reasoning steps before producing an answer.
# What is guided reasoning?

# Providing a predefined sequence of analytical steps to help the model solve a task consistently.

# What is the difference between CoT and structured output?
# CoT guides the problem-solving process. Structured output controls the format of the final response

import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL_NAME = "openai/gpt-oss-120b"


def generate_response(prompt):

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0,
            max_completion_tokens=500,
            reasoning_effort="low"
        )

        content = response.choices[0].message.content

        if not content:
            print("Empty response")
            return None

        return content.strip()

    except Exception as error:
        print("Groq API Error:", error)
        return None


customer_message = """
I need a lightweight red silk saree
for a wedding.

My budget is 5000 rupees.
I need delivery within 3 days.
"""


# APPROACH 1: ORDINARY PROMPTING

ordinary_prompt = f"""
Understand the customer request
and suggest a suitable saree.

Customer message:
{customer_message}

Do not invent product prices or availability.
"""


# APPROACH 2: STRUCTURED REASONING

structured_prompt = f"""
Analyse the customer message.

Follow these stages:

1. Identify the occasion.
2. Extract the preferred colour.
3. Identify the fabric.
4. Extract the budget.
5. Identify additional requirements.
6. List information requiring database verification.

Return the result as JSON with these fields:

occasion
color
fabric
budget
additional_requirements
verification_required

Do not invent product prices, stock
availability or delivery estimates.

Customer message:
{customer_message}
"""


if __name__ == "__main__":

    print("\n--- ORDINARY PROMPTING ---")

    ordinary_result = generate_response(
        ordinary_prompt
    )

    print(ordinary_result)

    print("\n--- STRUCTURED REASONING ---")

    structured_result = generate_response(
        structured_prompt
    )

    print(structured_result)

    client.close()
