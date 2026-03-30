import socket
import hmac
import hashlib
import time

SERVER_IP = "192.168.1.8"   # change to server IP
PORT = 5000

SECRET_KEY = b"cn_project_key"

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Secure Log Client Started")

while True:

    priority = input("Enter priority (1-4, press Enter for default): ").strip()

    if priority == "":
        priority = "3"   # default priority

    log = input("Enter log message: ").strip()

    if log == "":
        print(" Log message cannot be empty")
        continue

    timestamp = str(time.time())

    data = timestamp + "|" + priority + "|" + log

    signature = hmac.new(
        SECRET_KEY,
        data.encode(),
        hashlib.sha256
    ).hexdigest()

    message = data + "|" + signature

    client.sendto(message.encode(), (SERVER_IP, PORT))