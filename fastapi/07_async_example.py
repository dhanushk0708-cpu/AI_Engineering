import asyncio


async def customer_one():

    print("Customer 1: Started")

    await asyncio.sleep(3)

    print("Customer 1: Completed")


async def customer_two():

    print("Customer 2: Started")

    await asyncio.sleep(3)

    print("Customer 2: Completed")


async def main():

    await asyncio.gather(
        customer_one(),
        customer_two()
    )


asyncio.run(main())
