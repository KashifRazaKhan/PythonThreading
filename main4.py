import threading
from queue import Queue
import time
import random

q = Queue()

def producer():
    for i in range(5):
        item = f"Task-{i}"
        print(f"Produced: {item}")
        q.put(item)
        time.sleep(random.random())

    q.put(None)  # signal end

def consumer():
    while True:
        item = q.get()
        if item is None:
            break
        print(f"Consumed: {item}")
        time.sleep(random.random())

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)

p.start()
c.start()

p.join()
c.join()
