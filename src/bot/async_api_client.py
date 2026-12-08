import asyncio
import aiohttp
import logging
from aiohttp import ClientSession

from bot.config import BASE_URL, SSL_VERIFY_IGNORE


log = logging.getLogger('app').getChild('apiclient')


async def fetch_data(session: ClientSession, endpoint: str):
    async with session.get(endpoint) as resp:
        resp.raise_for_status()
        return await resp.json()


async def fetch_events():
    ssl = BASE_URL not in SSL_VERIFY_IGNORE
    connector = aiohttp.TCPConnector(ssl=ssl)
    timeout = aiohttp.ClientTimeout(total=10)
    endpoint = 'events'

    async with aiohttp.ClientSession(
        base_url=BASE_URL,
        connector=connector,
        timeout=timeout,
    ) as session:
        return await fetch_data(session=session, endpoint=endpoint)


def get_events():
    return asyncio.run(fetch_events())