
import multiprocessing

def update_inventory(inventory):
    inventory["stock"] -= 2
    print(f"Worker updated stock: {inventory['stock']}")

if __name__ == "__main__":

    manager = multiprocessing.Manager()
    inventory = manager.dict({"stock": 10})

    p1 = multiprocessing.Process(
        target=update_inventory,
        args=(inventory,)
    )

    p2 = multiprocessing.Process(
        target=update_inventory,
        args=(inventory,)
    )

    p1.start()
    p1.join()

    p2.start()
    p2.join()

    print("Final inventory:", inventory["stock"])

    manager.shutdown()
