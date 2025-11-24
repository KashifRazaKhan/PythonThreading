import threading
import requests

urls = [
    "https://jsonplaceholder.typicode.com/todos/1",
    "https://jsonplaceholder.typicode.com/todos/"
]

def download(url):
    print(f"Downloading: {url}")
    response = requests.get(url)
    print(f"Done: {url} -> {len(response.text)} bytes")

threads = []

for url in urls:
    t = threading.Thread(target=download, args=(url,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("All downloads completed")
print(threads)
