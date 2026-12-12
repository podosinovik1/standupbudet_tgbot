from datetime import datetime

from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, WebAppInfo, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.async_api_client import fetch_events

router = Router(name="start")

# @router.message(CommandStart())
# async def cmd_start(
#         message: Message,
# ) -> None:
#     await message.answer("Привет!")

@router.message(CommandStart())
async def start(message: Message):
    webAppInfo = WebAppInfo(url="https://standupbudet.ru")
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text='Наши мероприятия!', web_app=webAppInfo, style='danger'))
    
    await message.answer(text='Привет!', reply_markup=builder.as_markup())


@router.message(F.text == 'Актуальные мероприятия')
async def current_time(
    message: Message
) -> None:
    await message.answer(
        f"У бота сейчас на часах {datetime.now().strftime("%H:%M")}"
    )

@router.message(Command('events'))
async def current_events(
    message: Message
) -> None:
    events_data = await fetch_events()
    await message.answer(events_data[0]['name'])