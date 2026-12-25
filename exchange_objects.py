
import multiprocessing

def process_order(queue):
    order = queue.get()
    print(f"Worker received: {order}")
    print(f"Processing Order {order['id']}")

if __name__ == "__main__":

    queue = multiprocessing.Queue()

    order = {"id": 101, "product": "Laptop"}

    p = multiprocessing.Process(
        target=process_order,
        args=(queue,)
    )

    p.start()

    queue.put(order)

    p.join()
    queue.close()

    print("Order transferred successfully!")
