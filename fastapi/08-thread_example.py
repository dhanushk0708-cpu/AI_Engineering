import threading
import time


def customer(name):

    print(name, "started")

    time.sleep(3)

    print(name, "completed")


thread_one = threading.Thread(
    target=customer,
    args=("Customer 1",)
)

thread_two = threading.Thread(
    target=customer,
    args=("Customer 2",)
)


thread_one.start()
thread_two.start()


thread_one.join()
thread_two.join()


print("All customers completed")