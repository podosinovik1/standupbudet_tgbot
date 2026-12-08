import asyncio
from time import perf_counter


# Задача 1
async def greet(name, delay):
    print(f'hello, {name}')
    await asyncio.sleep(delay=delay)

async def main1():
    # Корутины запускаются последовательно, одна за другой
    start = perf_counter()
    await greet('Alice', 1)
    await greet('Bob', 2)
    await greet('Carol', 0.5)
    end = perf_counter()
    print(end-start)


# Задача 2
#! greet() из Задачи 1
# TODO вернуться, непонятен метод gather
# Мы запустили 3 задачи параллельно, результирующее время - время самой долгой задачи (корутины?)
async def main2():
    start = perf_counter()
    await asyncio.gather(
        greet('Alice', 1),
        greet('Bob', 2),
        greet('Carol', 0.5),
    )
    end = perf_counter()
    print(end-start)


# Задача 3
async def ticker_tocker(delay, n, msg):
    for _ in range(n):
        print(msg)
        await asyncio.sleep(delay)

async def main3():
    start = perf_counter()
    ticker = asyncio.create_task(ticker_tocker(1, 5, 'tick'))
    tocker = asyncio.create_task(ticker_tocker(2, 5, 'tock'))

    await ticker
    await tocker
    end = perf_counter()
    print(end-start)


# Задача 4
async def main4():
    # race
    data = (('Alice', 1), ('Bob', 2), ('Carol', 0.5))
    tasks = [asyncio.create_task(greet(d[0], d[1])) for d in data]
    done, pending = await asyncio.wait(
        tasks,
        return_when=asyncio.FIRST_COMPLETED
    )
    print(done)
    print(pending)



if __name__ == '__main__':
    main = main4
    asyncio.run(main())
