import socket

HOST = "127.0.0.1"
PORT = 8000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    while True:
        msg = input()
        s.sendall(bytes(msg, 'utf-8'))
        # print(s.recv(1024))