
import multiprocessing
import time

def process_order():
    print("Background order processing started")
    time.sleep(3)
    print("Background order processing completed")

if __name__ == "__main__":
    p = multiprocessing.Process(target=process_order)

    p.daemon = False
    p.start()

    print("Main program finished its task")

    p.join()

    print("All processing completed!")
