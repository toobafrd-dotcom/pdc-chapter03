
import multiprocessing
import time

class OrderWorker(multiprocessing.Process):

    def __init__(self, order_id):
        super().__init__()
        self.order_id = order_id

    def run(self):
        print(f"Processing Order {self.order_id}")
        time.sleep(2)
        print(f"Order {self.order_id} completed")


if __name__ == "__main__":

    p1 = OrderWorker(101)
    p2 = OrderWorker(102)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("All orders completed!")
