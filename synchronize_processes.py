
import multiprocessing
import time

def process_order(order_id, lock):

    with lock:
        print(f"Order {order_id} started")
        time.sleep(2)
        print(f"Order {order_id} completed")

if __name__ == "__main__":

    lock = multiprocessing.Lock()

    p1 = multiprocessing.Process(
        target=process_order, args=(101, lock)
    )

    p2 = multiprocessing.Process(
        target=process_order, args=(102, lock)
    )

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("All orders synchronized!")

