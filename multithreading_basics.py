# Multithreading in Python

import threading
import time


def task(name):
    print(f"Thread {name} starting...")
    time.sleep(1)
    print(f"Thread {name} finished!")


t1 = threading.Thread(target=task, args=("A",))
t2 = threading.Thread(target=task, args=("B",))

t1.start()
t2.start()

# t1.join() and t2.join() make the main program
# wait until both threads are done.
t1.join()
t2.join()

print("Main program finished after both threads.")
