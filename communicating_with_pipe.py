
import multiprocessing

def sender(conn):
    orders = [101, 102, 103]
    conn.send(orders)
    conn.close()

def receiver(conn):
    orders = conn.recv()

    for order in orders:
        print(f"Received Order: {order}")

    conn.close()

if __name__ == "__main__":
    parent_conn, child_conn = multiprocessing.Pipe()

    p1 = multiprocessing.Process(target=sender, args=(child_conn,))
    p2 = multiprocessing.Process(target=receiver, args=(parent_conn,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Communication completed!")
