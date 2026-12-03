import asyncio
import time
import httpx


API_URL = "http://127.0.0.1:8000/chat"


# One customer request
async def send_customer_request(client, customer_id, message):

    print(f"Customer {customer_id}: Request started")

    start = time.perf_counter()

    response = await client.post(
        API_URL,
        json={
            "message": message
        }
    )

    end = time.perf_counter()

    print(
        f"Customer {customer_id}: "
        f"Completed in {end - start:.2f} seconds"
    )

    return response


# Send multiple customer requests
async def main():

    async with httpx.AsyncClient(timeout=60.0) as client:

        start = time.perf_counter()

        results = await asyncio.gather(

            send_customer_request(
                client,
                1,
                "Suggest a wedding saree."
            ),

            send_customer_request(
                client,
                2,
                "Suggest a cotton saree."
            ),

            send_customer_request(
                client,
                3,
                "Suggest a silk saree."
            )

        )

        end = time.perf_counter()

        print("\n----- FINAL RESULTS -----")

        for index, response in enumerate(results, start=1):

            print(f"\nCustomer {index}")

            print("Status:", response.status_code)

            print("Response:", response.json())

        print("\nTotal execution time:", round(end - start, 2), "seconds")


if __name__ == "__main__":

    asyncio.run(main())