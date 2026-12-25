
import multiprocessing
import time

def process_order(order_id):
    process_name = multiprocessing.current_process().name

    print(f"{process_name}: Processing Order {order_id}")
    time.sleep(2)
    print(f"{process_name}: Order {order_id} completed")

if __name__ == "__main__":

    p1 = multiprocessing.Process(
        target=process_order,
        args=(101,),
        name="Order-Worker-1"
    )

    p2 = multiprocessing.Process(
        target=process_order,
        args=(102,),
        name="Order-Worker-2"
    )

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("All workers finished!")
