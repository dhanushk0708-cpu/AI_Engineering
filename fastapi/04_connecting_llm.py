import os

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field
from groq import Groq


# Load environment variables
load_dotenv()


# Initialize FastAPI
app = FastAPI()


# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing")

client = Groq(api_key=api_key)


# Request Model
class ChatRequest(BaseModel):
    message: str = Field(min_length=3)


# Response Model
class ChatResponse(BaseModel):
    reply: str
    status: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Sarees by Siva AI Backend is running!"
    }


# AI Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    # Get customer message
    customer_message = request.message

    # Send message to Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful customer support assistant for Sarees by Siva."
            },
            {
                "role": "user",
                "content": customer_message
            }
        ]
    )

    # Extract AI response
    ai_reply = response.choices[0].message.content

    # Return response to frontend
    return {
        "reply": ai_reply,
        "status": "success"
    }