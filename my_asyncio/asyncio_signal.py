"""
Не работает в Windows из-за особенностей архитектуры
"""

import asyncio, signal
from asyncio import AbstractEventLoop
from typing import Set


async def delay(secs):
    print(f'Сплю {secs} секунд')
    await asyncio.sleep(secs)
    print(f'Поспал {secs} секунд')
    return secs

def cancel_task():
    """Получает сигнал прерывания и закрывает последовательно запущенные задачи"""
    print('Получен сигнал SIGINT')
    tasks: Set[asyncio.Task] = asyncio.all_tasks()
    print(f'Снимается {len(tasks)} задач')
    [task.cancel() for task in tasks]

async def main():
    loop: AbstractEventLoop = asyncio.get_running_loop()
    loop.add_signal_handler(signal.CTRL_C_EVENT, cancel_task)
    await delay(10)

asyncio.run(main())