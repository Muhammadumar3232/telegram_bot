from aiogram.utils.keyboard import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="🏢 Biz haqimizda")
    button2 = KeyboardButton(text="💼 Ariza qoldiring")
    button3 = KeyboardButton(text="📞 Kontaktlar")
    button4 = KeyboardButton(text="💬 Qayta aloqa")
    button5 = KeyboardButton(text="🇺🇿/🇷🇺 Tilni o'zgartirish")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2],
            [button3, button4],
            [button5],
        ],
        resize_keyboard=True
    )
    return rkm

def language_keyboard():
    button = KeyboardButton(text="🇷🇺 Русский")
    button2 = KeyboardButton(text="🇺🇿 O‘zbekcha")
    button3 = KeyboardButton(text="🔙Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button , button2],
            [button3]
        ],
        resize_keyboard=True
    )
    return rkm

def rus_main_keyboard():
    button = KeyboardButton(text="🏢 О нас")
    button2 = KeyboardButton(text="💼 Оставить заявку")
    button3 = KeyboardButton(text="📞 Контакты")
    button4 = KeyboardButton(text="💬 Отзывы и предложения")
    button5 = KeyboardButton(text="🇺🇿/🇷🇺 изменить язык")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2],
            [button3, button4],
            [button5],
        ],
        resize_keyboard=True
    )
    return rkm

def bizhaqimizda_keyboard():
    button = KeyboardButton(text="🔰 Chegirma")
    button2 = KeyboardButton(text="📍Eng yaqin filial")
    button3 = KeyboardButton(text="🔙Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button , button2],
            [button3]
        ],
        resize_keyboard=True
    )
    return rkm


def ariza_keyboard():
    button = KeyboardButton(text="Головной офис")
    button2 = KeyboardButton(text="Сырдарья")
    button3 = KeyboardButton(text="Toshkent")
    button4 = KeyboardButton(text="Toshkent viloyati")
    button5 = KeyboardButton(text="🔙Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3, button4],
            [button5],
        ],
        resize_keyboard=True
    )
    return rkm

