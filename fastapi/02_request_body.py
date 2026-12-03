from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Define expected request structure
class ChatRequest(BaseModel):
    message: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Sarees by Siva AI Backend is running!"
    }


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    customer_message = request.message

    return {
        "customer_message": customer_message,
        "reply": "Message received successfully!"
    }