
import multiprocessing
import time

def order_worker(queue):
    while not queue.empty():
        order = queue.get()
        print(f"Worker processing Order: {order}")
        time.sleep(1)
        print(f"Order {order} completed")

if __name__ == "__main__":
    queue = multiprocessing.Queue()

    for order in [101, 102, 103, 104]:
        queue.put(order)

    p1 = multiprocessing.Process(target=order_worker, args=(queue,))
    p2 = multiprocessing.Process(target=order_worker, args=(queue,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("All orders completed!")
