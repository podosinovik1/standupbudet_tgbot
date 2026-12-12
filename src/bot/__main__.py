import asyncio

from aiogram import Bot, Dispatcher
import structlog

from bot.config import TOKEN
from bot.handlers import get_routers


logger = structlog.get_logger()


async def main() -> None:

    bot = Bot(
        token=TOKEN,
    )

    dp = Dispatcher()
    dp.include_routers(*get_routers())

    await logger.ainfo("Starting bot...")
    try:
        await dp.start_polling(bot)
    finally:
        await logger.ainfo("Bot stopped")


try:
    asyncio.run(main())
except KeyboardInterrupt:
    pass