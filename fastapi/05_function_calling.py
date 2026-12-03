# Customer
#    |
#    v
# React
#    |
#    v
# FastAPI
#    |
#    v
# Groq LLM
#    |
#    | Requests a function
#    v
# FastAPI / Python
#    |
#    v
# check_order_status()
#    |
#    v
# Order Database
#    |
#    v
# Function Result
#    |
#    v
# Groq LLM
#    |
#    v
# Final Customer Response


import os
import json

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field
from groq import Groq


# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI()

# Initialize Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


# -----------------------------
# REQUEST AND RESPONSE MODELS
# -----------------------------

class ChatRequest(BaseModel):
    message: str = Field(min_length=3)


class ChatResponse(BaseModel):
    reply: str
    status: str


# -----------------------------
# PYTHON BUSINESS LOGIC
# -----------------------------

def check_order_status(order_id: str):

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


# -----------------------------
# FUNCTION REGISTRY
# -----------------------------

available_functions = {
    "check_order_status": check_order_status
}


# -----------------------------
# TOOL SCHEMA
# -----------------------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "check_order_status",

            "description": (
                "Check the shipping status of a customer's order."
            ),

            "parameters": {
                "type": "object",

                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Customer order ID"
                    }
                },

                "required": ["order_id"]
            }
        }
    }
]


# -----------------------------
# HOME ENDPOINT
# -----------------------------

@app.get("/")
def home():

    return {
        "message": "Sarees by Siva AI Backend is running!"
    }


# -----------------------------
# CHAT ENDPOINT
# -----------------------------

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    messages = [
        {
            "role": "system",
            "content": """
            You are a customer support assistant for Sarees by Siva.

            When customers ask about order status,
            use the check_order_status tool.

            Never invent order information.

            Only report order details returned by the tool.
            """
        },

        {
            "role": "user",
            "content": request.message
        }
    ]

    # STEP 1: Send message and tools to Groq

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    response_message = response.choices[0].message

    # STEP 2: Check whether Groq requested a function

    if response_message.tool_calls:

        messages.append(response_message)

        # STEP 3: Execute requested functions

        for tool_call in response_message.tool_calls:

            function_name = tool_call.function.name

            # Verify requested function exists
            function_to_call = available_functions.get(function_name)

            if function_to_call is None:
                function_result = {
                    "error": "Unknown function requested"
                }

            else:
                # Convert JSON arguments into Python dictionary
                function_arguments = json.loads(
                    tool_call.function.arguments
                )

                # Execute Python function
                function_result = function_to_call(
                    **function_arguments
                )

            # STEP 4: Send function result back to Groq

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,
                "content": json.dumps(function_result)
            })

        # STEP 5: Ask Groq to generate final response

        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        ai_reply = final_response.choices[0].message.content

    else:

        # No function required
        ai_reply = response_message.content

    return {
        "reply": ai_reply or "I couldn't generate a response.",
        "status": "success"
    }


# | Field | Purpose |
# |---|---|
# | `name` | Function name |
# | `description` | Explains what the function does |
# | `parameters` | Defines accepted arguments |
# | `properties` | Defines argument names and types |
# | `required` | Specifies mandatory arguments |