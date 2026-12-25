
import multiprocessing

def process_order(order_id):
    print(f"Processing Order: {order_id}")

if __name__ == "__main__":
    namespace = multiprocessing.get_context("spawn")

    processes = []

    for order in [101, 102, 103]:
        p = namespace.Process(
            target=process_order,
            args=(order,)
        )
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("All orders processed!")
