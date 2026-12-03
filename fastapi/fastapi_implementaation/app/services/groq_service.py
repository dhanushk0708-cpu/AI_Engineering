from groq import AsyncGroq


async def generate_groq_response(
    client: AsyncGroq,
    message: str,
    model: str
) -> str:

    completion = await client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return completion.choices[0].message.content or ""