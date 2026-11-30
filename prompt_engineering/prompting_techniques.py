import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")

client = Groq(api_key=API_KEY)

MODEL_NAME = "openai/gpt-oss-120b"


def classify_message(prompt):

    try:
        response = client.chat.completions.create(
         model=MODEL_NAME,
         messages=[
        {
            "role": "system",
            "content": (
                "You are a customer message classification assistant. "
                "Return only the correct category."
            )
        },
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0,
    max_completion_tokens=300,
    reasoning_effort="low"
)

        return response.choices[0].message.content

    except Exception as e:
        print("Groq API Error:", e)
        return None


# ZERO-SHOT
zero_shot_prompt = """
Classify the customer message into:

ORDER_TRACKING
RETURN_REQUEST
PRODUCT_ENQUIRY
PRICE_ENQUIRY
GENERAL_MESSAGE

Message: Where is my parcel?

Return only the category.
"""


# ONE-SHOT
one_shot_prompt = """
Classify customer messages.

Example:
Message: I want to return my saree.
Category: RETURN_REQUEST

Now classify:
Message: Where is my parcel?

Return only the category.
"""


# FEW-SHOT
few_shot_prompt = """
Classify customer messages into:

ORDER_TRACKING
RETURN_REQUEST
PRODUCT_ENQUIRY
PRICE_ENQUIRY
GENERAL_MESSAGE

Examples:

Message: Where is my parcel?
Category: ORDER_TRACKING

Message: I want to return my saree.
Category: RETURN_REQUEST

Message: Show me silk sarees.
Category: PRODUCT_ENQUIRY

Message: What is the price?
Category: PRICE_ENQUIRY

Message: Thank you.
Category: GENERAL_MESSAGE

Now classify:
Message: Do you have red silk sarees?

Return only the category.
"""


if __name__ == "__main__":

    print("\nZERO-SHOT RESULT:")
    print(classify_message(zero_shot_prompt))

    print("\nONE-SHOT RESULT:")
    print(classify_message(one_shot_prompt))

    print("\nFEW-SHOT RESULT:")
    print(classify_message(few_shot_prompt))

    client.close()