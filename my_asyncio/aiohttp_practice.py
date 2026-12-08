import asyncio
import aiohttp
from aiohttp import ClientSession
from util import async_timer, timer
from collections import Counter
import requests


async def fetch_status(session: ClientSession, url: str) -> int:
    async with session.get(url) as result:
        return result.status


@async_timer()
async def main():
    async with aiohttp.ClientSession() as session:
        urls =  ['https://www.standupbudet.ru' for _ in range(10)]
        reqs =  [fetch_status(session, url) for url in urls]
        statuses = await asyncio.gather(*reqs)
    print(Counter(statuses))

asyncio.run(main())      
 
@timer()
def req():
    for _ in range(10):
        s = requests.get('https://www.standupbudet.ru', verify=False)
req()