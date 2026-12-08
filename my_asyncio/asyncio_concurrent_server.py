"""
Задача
Разработать сервер, принимающий и обрабатывающий несколько соединений, не блокируя каждый
"""

import asyncio
import socket

asyncio.BaseEventLoop.sock_recv

async def listen_for_conn(
                socket,
                loop
            ):
    # бесконечно ждем новые подключения
    while True:
        # приостанавливаем listen_for_conn -> вызываем выполнение sock_accept()
        conn, addr = await loop.sock_accept(socket)
        print(f'подключение {addr}')
        # БАГ: await print_msg приостанавливает выполение listen_for_conn пока соединение клиента не будет завершено.
        # await print_msg(conn, loop)
        # необходимо создат task
        asyncio.create_task(print_msg(conn, loop))

async def print_msg(
            socket,
            loop
        ):
    while data := await loop.sock_recv(socket, 10):
        print(data)


async def main():
    server_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 8000))
    server_socket.listen()
    server_socket.setblocking(False)
    # приостанавливаем main -> вызываем выполнение listen_for_conn
    await listen_for_conn(server_socket, asyncio.get_event_loop())

asyncio.run(main())