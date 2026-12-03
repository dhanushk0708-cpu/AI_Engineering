import time
import multiprocessing


def calculate(number):

    print(f"Process started: {number}")

    total = 0

    for i in range(20_000_000):

        total += i

    print(f"Process completed: {number}")

    return total


if __name__ == "__main__":

    start = time.perf_counter()

    with multiprocessing.Pool(processes=3) as pool:

        results = pool.map(
            calculate,
            [1, 2, 3]
        )

    end = time.perf_counter()

    print("Results:", results)

    print(f"Total time: {end - start:.2f} seconds")