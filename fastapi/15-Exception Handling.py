# What is an exception?
# An exception is an error that occurs while a program is executing.
# exception handling in FastAPI
# FastAPI provides HTTPException.

# It allows us to return an appropriate HTTP status code and error message.
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/orders/{order_id}")
async def get_order(order_id: str):

    orders = {
        "SIVA1025": "Shipped",
        "SIVA1026": "Processing"
    }

    if order_id not in orders:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return {
        "order_id": order_id,
        "status": orders[order_id]
    }





# Important HTTP status codes
# Status	Meaning	Example
# 200	OK	Request successful
# 201	Created	New resource created
# 400	Bad Request	Invalid request
# 401	Unauthorized	Authentication missing or invalid
# 403	Forbidden	User lacks permission
# 404	Not Found	Order doesn't exist
# 422	Validation Error	Invalid Pydantic input
# 429	Too Many Requests	Rate limit exceeded
# 500	Internal Server Error	Unexpected application error
# 502	Bad Gateway	Invalid upstream response
# 503	Service Unavailable	Temporary service unavailability
# 504	Gateway Timeout	Upstream request timed out