from aiogram import Router
from aiogram.types import Message

router_echo = Router()

@router_echo.message()
async def echo_handler(message: Message):
    if message.text:
        await message.answer(message.text)
