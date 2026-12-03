from fastapi import FastAPI

# Import the chat router
from app.routes.chat import router as chat_router

# Create the main application
app = FastAPI(
    title="AI Engineering Application"
)

# Register the chat router
app.include_router(chat_router)
# It connects the chat router to the main FastAPI application.

# Without registering the router, its endpoints won't be included in the application.


@app.get("/")
async def home():

    return {
        "message": "Main application is running"
    }



        #          USER
        #            |
        #            v
        #       main.py
        #            |
        #            v
        #   app.include_router()
        #            |
        #            v
        #      routes/chat.py
        #            |
        #            v
        #       API RESPONSE


from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    message = request.message

    return ChatResponse(
        response=f"You said: {message}"
    )

# FastAPI automatically:
# 1. Reads the incoming JSON.
# 2. Validates it using ChatRequest.
# 3. Passes the validated data to the endpoint.

# response_model=ChatResponse

# This tells FastAPI what response structure to expect.

# We are no longer manually validating the request inside the endpoint.

#              CLIENT
#                 |
#                 | JSON Request
#                 v
#           routes/chat.py
#                 |
#                 v
#        schemas/chat.py
#                 |
#           Validation
#                 |
#                 v
#         Endpoint Executes
#                 |
#                 v
#          ChatResponse
#                 |
#                 v
#           JSON Response

# Schema	,                 Database model
# Defines API data structure	Represents database tables
# Usually uses Pydantic	Usually uses SQLAlchemy
# Validates incoming/outgoing data	Maps application objects to database records
# Used by API endpoints	Used for database operations


# service.py after
from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import generate_response

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    # Call the service layer
    result = await generate_response(request.message)

    # Return the API response
    return ChatResponse(response=result)

# The route sends the validated message to the service.

# The service executes the business logic and returns the result.

# The route then prepares the HTTP response.

# Implement lifespan
from contextlib import asynccontextmanager

from fastapi import FastAPI
from groq import AsyncGroq

from app.config import settings
from app.routes.chat import router as chat_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    # STARTUP: Create shared Groq client
    app.state.groq_client = AsyncGroq(
        api_key=settings.groq_api_key,
        timeout=settings.api_timeout,
        max_retries=0
    )

    yield

    # SHUTDOWN: Close the client
    await app.state.groq_client.close()


app = FastAPI(
    title="AI Engineering Application",
    lifespan=lifespan
)

app.include_router(chat_router)

# Exception handling
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import OrderNotFoundError


app = FastAPI()


@app.exception_handler(OrderNotFoundError)
async def order_not_found_handler(
    request: Request,
    exc: OrderNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "error": "ORDER_NOT_FOUND",
            "message": str(exc)
        }
    )
