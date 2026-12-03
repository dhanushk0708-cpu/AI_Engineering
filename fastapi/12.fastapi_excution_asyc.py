import os

from dotenv import load_dotenv
from groq import AsyncGroq

from fastapi import FastAPI
from pydantic import BaseModel, Field


# --------------------------------
# CONFIGURATION
# --------------------------------

load_dotenv()

MODEL = "openai/gpt-oss-120b"


# --------------------------------
# FASTAPI APPLICATION
# --------------------------------

app = FastAPI()


# --------------------------------
# ASYNC GROQ CLIENT
# --------------------------------

client = AsyncGroq(
    api_key=os.getenv("GROQ_API_KEY")
)


# --------------------------------
# REQUEST MODEL
# --------------------------------

class ChatRequest(BaseModel):

    message: str = Field(min_length=3)


# --------------------------------
# RESPONSE MODEL
# --------------------------------

class ChatResponse(BaseModel):

    reply: str
    status: str


# --------------------------------
# ASYNC CHAT ENDPOINT
# --------------------------------

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    # Send request to Groq asynchronously
    response = await client.chat.completions.create(

        model=MODEL,

        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful customer support "
                    "assistant for Sarees by Siva."
                )
            },
            {
                "role": "user",
                "content": request.message
            }
        ]
    )

    # Extract response
    reply = response.choices[0].message.content

    return ChatResponse(
        reply=reply or "",
        status="success"
    )