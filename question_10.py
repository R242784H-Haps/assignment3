"""
Write a simple client-server program:
The server should listen for incoming connections and send a message "Hello from
server!".
The client should connect to the server and receive the message.
Include basic error handling for network operations.
"""

import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65432

# Server function
def run_server():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, PORT))
            s.listen()
            print(f"Server listening on {HOST}:{PORT}...")
            conn, addr = s.accept()
            with conn:
                print(f"Connected by {addr}")
                conn.sendall(b"Hello from server!")
    except Exception as e:
        print("Server error:", e)

# Client function
def run_client():
    time.sleep(1)  # Give server time to start
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            data = s.recv(1024)
            print("Client received:", data.decode())
    except Exception as e:
        print("Client error:", e)

# Run server and client in separate threads
server_thread = threading.Thread(target=run_server)
client_thread = threading.Thread(target=run_client)

server_thread.start()
client_thread.start()

server_thread.join()
client_thread.join()
