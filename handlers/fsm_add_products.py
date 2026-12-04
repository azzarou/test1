from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

router_fsm = Router()

class ProductState(StatesGroup):
    name = State()
    price = State()

@router_fsm.message(Command("add_product"))
async def start_add_product(message: Message, state: FSMContext):
    await state.set_state(ProductState.name)
    await message.answer("Введите название напитка:")

@router_fsm.message(ProductState.name)
async def process_name(message: Message, state: FSMContext):
    if not message.text:
        await message.answer("Пожалуйста, введите название напитка текстом:")
        return

    await state.update_data(name=message.text)
    await state.set_state(ProductState.price)
    await message.answer("Введите цену напитка:")

@router_fsm.message(ProductState.price)
async def process_price(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Цена должна быть числом! Введите ещё раз:")
        return

    data = await state.get_data()
    await state.clear()
    await message.answer(f"✅ Напиток «{data['name']}» по цене {message.text} добавлен!")
