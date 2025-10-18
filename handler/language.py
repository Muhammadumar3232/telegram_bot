from aiogram import types, Router, F
from keyboard.default_keyboard import language_keyboard
from keyboard.default_keyboard import main_keyboard , rus_main_keyboard

router = Router()

@router.message(F.text == "🇺🇿/🇷🇺 Tilni o'zgartirish")
async def send_message(message: types.Message):
    await message.answer(text="""Kerakli tilni tanlang.""",
                         reply_markup = language_keyboard())


@router.message(F.text == "🔙Назад")

async def send_message(message: types.Message):

    await message.answer(text="""Ortga""",

                            reply_markup = main_keyboard())

@router.message(F.text == "🇺🇿 O‘zbekcha")
async def send_message(message: types.Message):
    await message.answer(text="""Uzbek tilini tanladingiz""",
                            reply_markup=main_keyboard())

@router.message(F.text == "🇷🇺 Русский")
async def send_message(message: types.Message):
    await message.answer(text="""Вы выбрали русский язык""",
                            reply_markup=rus_main_keyboard())


