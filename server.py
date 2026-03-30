import socket
import hmac
import hashlib
import time
from queue import PriorityQueue

PORT = 5000
SECRET_KEY = b"cn_project_key"

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("0.0.0.0", PORT))

server.settimeout(1)

print("Secure Log Server running on port", PORT)

log_queue = PriorityQueue(maxsize=100)

start_time = time.time()
log_count = 0


def verify_message(message):
    try:
        timestamp, priority, log, recv_sig = message.rsplit("|", 3)

        data = timestamp + "|" + priority + "|" + log

        calc_sig = hmac.new(
            SECRET_KEY,
            data.encode(),
            hashlib.sha256
        ).hexdigest()

        if calc_sig == recv_sig:

            # Safe priority conversion
            try:
                priority = int(priority)
                if priority < 1 or priority > 4:
                    priority = 3
            except:
                priority = 3

            return float(timestamp), priority, log

        else:
            return None

    except:
        return None


while True:

    try:
        data, addr = server.recvfrom(1024)
        message = data.decode()

        verified = verify_message(message)

        if not verified:
            print(" Invalid or tampered message from", addr)
            continue

        timestamp, priority, log = verified

        # Backpressure
        if log_queue.full():
            print(" Queue full → dropping log")
            continue

        log_queue.put((priority, timestamp, addr, log))

    except socket.timeout:
        pass

    # Process logs
    while not log_queue.empty():

        pr, ts, client, msg = log_queue.get()

        readable_time = time.strftime(
            "%Y-%m-%d %H:%M:%S",
            time.localtime(ts)
        )

        print(f"[Priority {pr}] [{readable_time}] {client} : {msg}")

        log_count += 1

    # Throughput calculation every 10 sec
    current_time = time.time()
    elapsed = current_time - start_time

    if elapsed >= 10:

        throughput = log_count / elapsed

        print("\n===== THROUGHPUT REPORT =====")
        print("Logs processed:", log_count)
        print("Time window:", round(elapsed, 2), "seconds")
        print("Throughput:", round(throughput, 2), "logs/sec")
        print("=============================\n")

        start_time = current_time
        log_count = 0