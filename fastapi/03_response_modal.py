from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


# Expected incoming data
class ChatRequest(BaseModel):
    message: str = Field(min_length=3)


# Expected outgoing data
class ChatResponse(BaseModel):
    reply: str
    status: str


@app.get("/")
def home():
    return {
        "message": "Sarees by Siva AI Backend is running!"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    customer_message = request.message

    return {
        "reply": f"You sent: {customer_message}",
        "status": "success"
    }