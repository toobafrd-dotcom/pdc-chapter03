
import multiprocessing
import time

def process_order(order_id, barrier):
    print(f"Worker {order_id} is preparing order")

    time.sleep(order_id)

    print(f"Worker {order_id} is waiting")

    barrier.wait()

    print(f"Worker {order_id} started final processing")

if __name__ == "__main__":
    barrier = multiprocessing.Barrier(3)

    processes = []

    for i in range(1, 4):
        p = multiprocessing.Process(
            target=process_order,
            args=(i, barrier)
        )
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("All workers completed!")
