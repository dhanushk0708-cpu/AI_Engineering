import time
import asyncio
import threading


# --------------------------------
# 1. SYNCHRONOUS EXECUTION
# --------------------------------

def sync_customer(customer_id):

    print(f"Customer {customer_id}: Started")

    # Simulate waiting for an external API
    time.sleep(3)

    print(f"Customer {customer_id}: Completed")


def run_synchronous():

    print("\n--- SYNCHRONOUS EXECUTION ---")

    start = time.perf_counter()

    sync_customer(1)
    sync_customer(2)
    sync_customer(3)

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


# --------------------------------
# 2. ASYNCHRONOUS EXECUTION
# --------------------------------

async def async_customer(customer_id):

    print(f"Customer {customer_id}: Started")

    # Suspend this task while waiting
    await asyncio.sleep(3)

    print(f"Customer {customer_id}: Completed")


async def run_asynchronous():

    print("\n--- ASYNCHRONOUS EXECUTION ---")

    start = time.perf_counter()

    await asyncio.gather(
        async_customer(1),
        async_customer(2),
        async_customer(3)
    )

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


# --------------------------------
# 3. MULTITHREADING
# --------------------------------

def thread_customer(customer_id):

    print(f"Customer {customer_id}: Started")

    time.sleep(3)

    print(f"Customer {customer_id}: Completed")


def run_multithreading():

    print("\n--- MULTITHREADING ---")

    start = time.perf_counter()

    threads = []

    for customer_id in range(1, 4):

        thread = threading.Thread(
            target=thread_customer,
            args=(customer_id,)
        )

        threads.append(thread)

        thread.start()

    # Wait for all threads
    for thread in threads:
        thread.join()

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


# --------------------------------
# MAIN PROGRAM
# --------------------------------

if __name__ == "__main__":

    run_synchronous()

    asyncio.run(run_asynchronous())

    run_multithreading()