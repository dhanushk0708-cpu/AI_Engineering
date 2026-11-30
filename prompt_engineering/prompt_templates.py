
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL_NAME = "openai/gpt-oss-120b"


# REUSABLE PRODUCT PROMPT

PRODUCT_TEMPLATE = """
You are a Sarees by Siva shopping assistant.

Customer message: {message}

Budget: {budget}

Preferred colour: {color}

Provide a helpful recommendation.

Never invent product prices or availability.
"""


# REUSABLE TRACKING PROMPT

TRACKING_TEMPLATE = """
You are a Sarees by Siva order tracking assistant.

Customer name: {customer_name}

Order ID: {order_id}

Tracking status: {tracking_status}

Explain the shipment status in simple language.

Do not invent tracking information.
"""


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
            max_completion_tokens=400,
            reasoning_effort="low"
        )

        content = response.choices[0].message.content

        if not content:
            return "Empty response"

        return content.strip()

    except Exception as error:
        return f"API Error: {error}"


# PRODUCT ENQUIRY

product_prompt = PRODUCT_TEMPLATE.format(
    message="I need a red silk saree for a wedding",
    budget=5000,
    color="Red"
)


# ORDER TRACKING

tracking_prompt = TRACKING_TEMPLATE.format(
    customer_name="Rahul",
    order_id="SBS1024",
    tracking_status="Shipped"
)


if __name__ == "__main__":

    print("\n--- PRODUCT ENQUIRY ---")

    print(generate_response(product_prompt))

    print("\n--- ORDER TRACKING ---")

    print(generate_response(tracking_prompt))

    client.close()
