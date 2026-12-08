# import asyncio
# import requests

# async def req():
#     resp = requests.get(
#         url='https://localhost',
#         verify=False
#         )
#     await asyncio.sleep(2)
#     print(resp.status_code)

# async def cor() -> None:
#     print('hello world!')

# async def main() -> None:
#     await req()
#     await cor()


# asyncio.run(main())


# import asyncio

# async def delay(delay_seconds: int) -> int:
#     print(f'sleeping for {delay_seconds} second(s)')
#     await asyncio.sleep(delay_seconds)
#     print(f'finished sleeping for {delay_seconds} second(s)')
#     return delay_seconds

# async def add_one(number: int) -> int:
#     return number + 1
 
# async def hello_world_message() -> str:
#     await delay(1)
#     return 'Hello World!'
 
# async def main() -> None:
#     message = await hello_world_message()
#     one_plus_one = await add_one(1)
#     print(one_plus_one)
#     print(message)
 
# asyncio.run(main())


# import asyncio

# async def delay(secs):
#     print(f'Сплю {secs} секунд')
#     await asyncio.sleep(secs)
#     print(f'Поспал {secs} секунд')
#     return secs

# async def main(task_mode=True):

#     sleep_for_three = asyncio.create_task(delay(3)) if task_mode else delay(3)
#     sleep_for_two = asyncio.create_task(delay(2)) if task_mode else delay(2)

#     await sleep_for_three
#     await sleep_for_two

# asyncio.run(main())
# print()
# asyncio.run(main(task_mode=False))


# import asyncio
# from asyncio import CancelledError


# async def main():
#     long_task = asyncio.create_task(delay(10))

#     seconds_elapsed = 0

#     while not long_task.done():
#         print('Задача не закончилась, проверка')
#         await asyncio.sleep(1)
#         seconds_elapsed += 1
#         if seconds_elapsed == 5:
#             long_task.cancel()

#     try:
#         await long_task
#     except CancelledError:
#         print('Задача снята')

# asyncio.run(main())


# import asyncio
# from asyncio import CancelledError
# from util import delay


# async def main():
#     long_task = asyncio.create_task(delay(5))

#     secs = 0

#     while not long_task.done():
#         print('Задача не закончилась, проверка через секунду')
#         await asyncio.sleep(1)
#         secs += 1
#         if secs == 5:
#             long_task.cancel()

#     try:
#         await long_task
#     except CancelledError:
#         print('Задача снята')

# asyncio.run(main())


from asyncio import Future
import asyncio

def make_request() -> Future:
    future = Future()
    # создаем задачу, которая асинхронно установит значение future
    # TODO почему определение функции после вызова не вызывает ошибку?
    asyncio.create_task(set_future_value(future))
    return future

async def set_future_value(future) -> None:
    await asyncio.sleep(1)
    future.set_result(42)

async def main():
    future = make_request()
    print(f'Будущий объект готов? {future.done()}')
    # TODO почему объект future возвращает установленное в него значение?
    value = await future
    print(f'Будущий объект готов? {future.done()}')
    print(value)

asyncio.run(main())