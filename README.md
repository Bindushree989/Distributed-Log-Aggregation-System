# Distributed-Log-Aggregation-System

# Project overview
This project implements a secure real-time log streaming system using UDP. 
Multiple clients send log messages to a central server where logs are verified, prioritized, and processed efficiently.

# Features
- Secure communication using HMAC (SHA-256)
- UDP-based log transmission
- Priority-based log processing
- Backpressure handling using bounded queue
- Time ordering of logs
- Throughput evaluation every 10 seconds
- Supports multiple clients

# Tech stack 
- Python
- Socket Programming
- HMAC (hashlib)
- PriorityQueue

# How to Run
1. Run server:
   python server.py
2. Run client:
   python client.py
3. Enter log messages from client

# Security Design

- This project uses HMAC (SHA-256) to ensure message integrity and authentication.
- Each log message is signed using a secret key on the client side.  
The server recomputes the signature and verifies it before processing the log.
- Since UDP is connectionless and does not support TLS, HMAC acts as a lightweight security mechanism.
   
# Performance Evaluation

- The system measures throughput every 10 seconds.
- Throughput is calculated as:
logs processed / time (logs per second)
- This helps evaluate how efficiently the server processes incoming logs under load.

# Architecture

Client → Server (UDP)

1. Client creates log message
2. Adds timestamp and optional priority
3. Generates HMAC signature
4. Sends message via UDP
5. Server receives and verifies HMAC
6. Logs are stored in a priority queue
7. Logs are processed and throughput is calculated