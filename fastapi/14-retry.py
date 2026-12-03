import asyncio

from groq import (
    APIConnectionError,
    APITimeoutError,
    RateLimitError,
    InternalServerError
)


async def call_groq_with_retry(client, **kwargs):

    max_attempts = 3

    for attempt in range(1, max_attempts + 1):

        try:

            print(f"Groq API attempt: {attempt}")

            response = await client.chat.completions.create(
                **kwargs
            )

            return response

        except (
            APIConnectionError,
            APITimeoutError,
            RateLimitError,
            InternalServerError
        ):

            if attempt == max_attempts:
                print("All retry attempts failed")
                raise

            wait_time = 2 ** (attempt - 1)

            print(
                f"Temporary failure. Retrying after {wait_time} seconds."
            )

            await asyncio.sleep(wait_time)

#  Important reliability warning
# We should not retry every exception.

# For example:
# - Invalid API key → Don't retry.
# - Invalid model name → Don't retry.
# - Invalid request → Don't retry.
# - Temporary network failure → Retry.
# - Rate limit → Retry carefully.
# - Temporary server failure → Retry carefully.

# Exception	Meaning
# APITimeoutError	Request took too long
# APIConnectionError	Could not connect
# RateLimitError	HTTP 429
# InternalServerError	HTTP 5xx

# 2. What is exponential backoff?
# Exponential backoff means increasing the waiting time between retry attempts.

# Example:
# Attempt	Waiting time
# First retry	1 second
# Second retry	2 seconds
# Third retry	4 seconds