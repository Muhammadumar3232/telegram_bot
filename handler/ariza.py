from aiogram import types, Router, F
from aiogram.types import FSInputFile
from keyboard.default_keyboard import ariza_keyboard

router = Router()

@router.message(F.text == "💼 Ariza qoldiring")
async def send_message(message: types.Message):
    await message.answer(text="""Sizni rezyumeingizni to'ldirishni boshlaymiz
    📍 Viloyatni tanlang
    """,
                         reply_markup=ariza_keyboard())

    # "Sizni rezyumeingizni to'ldirishni boshlaymiz"
    # "📍 Viloyatni tanlang"
