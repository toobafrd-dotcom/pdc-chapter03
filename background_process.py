
import multiprocessing
import time

def process_order():
    while True:
        print("Background worker: Checking new orders...")
        time.sleep(1)

if __name__ == "__main__":

    p = multiprocessing.Process(
        target=process_order,
        name="Background-Order-Worker"
    )

    p.daemon = True
    p.start()

    print("Main program is running...")

    time.sleep(3)

    print("Main program finished!")
