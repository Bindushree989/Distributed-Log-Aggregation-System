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


   
