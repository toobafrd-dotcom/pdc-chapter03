
import multiprocessing
import time


# Function to process an order
def process_order(order_id):
    print(f"Order {order_id} is being processed")

    time.sleep(2)

    print(f"Order {order_id} has been completed")


if __name__ == "__main__":

    # Creating processes
    p1 = multiprocessing.Process(
        target=process_order,
        args=(101,)
    )

    p2 = multiprocessing.Process(
        target=process_order,
        args=(102,)
    )

    p3 = multiprocessing.Process(
        target=process_order,
        args=(103,)
    )

    # Starting processes
    p1.start()
    p2.start()
    p3.start()

    # Waiting for processes to finish
    p1.join()
    p2.join()
    p3.join()

    print("All orders have been processed!")
