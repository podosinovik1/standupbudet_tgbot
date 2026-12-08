import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('127.0.0.1', 8000))
server_socket.listen()
server_socket.setblocking(False)

try:
    while True:
        conn, addr = server_socket.accept()
        conn.setblocking(False)
        print(f'Подключение от {addr}')
        with conn:                                  # гарантированно закроется
            try:
                buffer = b''
                while buffer[-2:] != b'\r\n':
                    data = conn.recv(1024)
                    if not data:                    # корректное закрытие
                        break
                    print(f'Получено: {data!r}')
                    buffer += data
                if buffer:
                    print(f'Всё: {buffer!r}')
                    conn.sendall(buffer)
            except ConnectionError as e:            # RST / abort
                print(f'Клиент {addr} оборвал связь: {e}')
finally:
    server_socket.close()
