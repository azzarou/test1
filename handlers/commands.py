from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from handlers.buttons import main_buttons, menu_inline


router_commands = Router()

@router_commands.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Добро пожаловать в кафе!", reply_markup=main_buttons)
    await message.answer("Выберите раздел:", reply_markup=menu_inline)

@router_commands.message(Command("menu"))
async def cmd_menu(message: Message):
    text = (
        "📋 Список всех команд:\n"
        "/start — Запустить бота\n"
        "/menu — Показать список команд\n"
        "/mem — Показать мем\n"
        "/add_product — Добавить напиток в меню"
    )
    await message.answer(text)

@router_commands.message(Command("mem"))
async def cmd_mem(message: Message):
    await message.answer("😂 Когда код запустился с первого раза без ошибок!")

@router_commands.message(F.text.lower() == "пока")
async def cmd_bye(message: Message):
    await message.answer("До встречи!")

@router_commands.callback_query(F.data == "mem")
async def process_mem(callback: CallbackQuery):
    await callback.message.answer("😂 Вот ваш мем!")
    await callback.answer()

@router_commands.callback_query(F.data == "about")
async def process_about(callback: CallbackQuery):
    await callback.message.answer("☕ Мы — уютное кафе с лучшим авторским кофе и десертами!")
    await callback.answer()
