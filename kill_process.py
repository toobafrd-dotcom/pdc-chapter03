
import multiprocessing
import time

def process_order():
    while True:
        print("Processing orders...")
        time.sleep(1)

if __name__ == "__main__":

    p = multiprocessing.Process(target=process_order)

    p.start()

    time.sleep(3)

    print("Stopping order processing worker...")

    p.terminate()
    p.join()

    print("Worker stopped!")
