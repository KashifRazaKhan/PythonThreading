import time
import threading
from multiprocessing import Process

def cpu_task(n):
    count = 0
    for _ in range(n):
        count += 1

# THREADING
def test_threads():
    threads = [threading.Thread(target=cpu_task, args=(20_000_000,)) for _ in range(4)]
    start = time.time()
    for t in threads: t.start()
    for t in threads: t.join()
    print("Threading:", time.time() - start)

# MULTIPROCESSING
def test_processes():
    procs = [Process(target=cpu_task, args=(20_000_000,)) for _ in range(4)]
    start = time.time()
    for p in procs: p.start()
    for p in procs: p.join()
    print("Multiprocessing:", time.time() - start)

test_threads()
test_processes()
