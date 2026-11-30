# Function Calling: The LLM requests our backend to execute a particular function, receives its result and uses that result to generate a response.

# Customer
#    |
#    v
# "Where is my order SIVA1025?"
#    |
#    v
#     LLM
#    |
#    v
# Identifies that order information is needed
#    |
#    v
# Requests check_order_status("SIVA1025")
#    |
#    v
# Python Backend
#    |
#    v
# Executes the function
#    |
#    v
# Database
#    |
#    v
# Returns order status
#    |
#    v
# LLM receives the result
#    |
#    v
# Generates customer-friendly response

import os
import json

from dotenv import load_dotenv
from groq import Groq


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# ==========================================
# 2. PYTHON FUNCTION
# ==========================================

def check_order_status(order_id: str):

    # Temporary order database
    orders = {
        "SIVA1025": {
            "status": "Shipped",
            "courier": "DTDC"
        },
        "SIVA1026": {
            "status": "Processing",
            "courier": "Not assigned"
        }
    }

    order = orders.get(order_id)

    if order is None:
        return {
            "error": "Order not found"
        }

    return {
        "order_id": order_id,
        "status": order["status"],
        "courier": order["courier"]
    }


# ==========================================
# 3. AVAILABLE FUNCTION REGISTRY
# ==========================================

available_functions = {
    "check_order_status": check_order_status
}


# ==========================================
# 4. TOOL DEFINITION
# ==========================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "check_order_status",

            "description": (
                "Check the shipment status of a customer's "
                "order using the order ID."
            ),

            "parameters": {
                "type": "object",

                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Customer's order ID"
                    }
                },

                "required": ["order_id"]
            }
        }
    }
]


# ==========================================
# 5. CUSTOMER MESSAGE
# ==========================================

customer_message = "Where is my order SIVA1025?"


messages = [
    {
        "role": "system",
        "content": (
            "You are a Sarees by Siva customer support assistant. "
            "Use the check_order_status tool when customers ask "
            "about their order status. Never invent order information."
        )
    },

    {
        "role": "user",
        "content": customer_message
    }
]


# ==========================================
# 6. SEND REQUEST TO GROQ
# ==========================================

response = client.chat.completions.create(

    model="openai/gpt-oss-120b",

    messages=messages,

    tools=tools,

    tool_choice="auto"
)


response_message = response.choices[0].message


# ==========================================
# 7. CHECK AND EXECUTE TOOL CALLS
# ==========================================

if response_message.tool_calls:

    print("\nLLM REQUESTED A FUNCTION")

    # Add assistant tool-call message to history
    messages.append(response_message)

    for tool_call in response_message.tool_calls:

        function_name = tool_call.function.name

        function_arguments = json.loads(
            tool_call.function.arguments
        )

        print("\nFunction:", function_name)
        print("Arguments:", function_arguments)

        # Find the requested Python function
        function_to_call = available_functions.get(function_name)

        if function_to_call is None:

            function_result = {
                "error": "Unknown function requested"
            }

        else:

            # Execute the Python function
            function_result = function_to_call(
                **function_arguments
            )

        print("\nPYTHON FUNCTION RESULT:")
        print(function_result)

        # Send function result back to Groq
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": function_name,
            "content": json.dumps(function_result)
        })


    # ==========================================
    # 8. GET FINAL RESPONSE FROM GROQ
    # ==========================================

    final_response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=messages
    )

    print("\nFINAL CUSTOMER RESPONSE:")

    print(
        final_response.choices[0].message.content
    )


else:

    print("\nLLM RESPONSE:")

    print(response_message.content)
