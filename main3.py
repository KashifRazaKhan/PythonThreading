import threading

counter = 0
lock = threading.Lock()

def add_one():
    global counter
    for _ in range(100):
        lock.acquire()
        counter += 1
        lock.release()

threads = []

for _ in range(5):
    t = threading.Thread(target=add_one)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(counter)
