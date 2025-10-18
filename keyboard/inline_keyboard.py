from aiogram.utils.keyboard import InlineKeyboardMarkup, InlineKeyboardButton


def contact_inline():
    button = InlineKeyboardButton(text="Facebook", callback_data="fb")
    button2 = InlineKeyboardButton(text="Web_site", callback_data="web")
    button3 = InlineKeyboardButton(text="Instagram", callback_data="insta")
    ikm = InlineKeyboardMarkup(
        inline_keyboard=[
            [button, button2],
            [button3]
        ]
    )
    return ikm


# def photo_inline():
#     button = InlineKeyboardButton(text="👍 Like", callback_data="like")
#     button2 = InlineKeyboardButton(text="👎 Dislike", callback_data="dislike")
#     button3 = InlineKeyboardButton(text="⬅️ Back", callback_data="back2")
#     ikm = InlineKeyboardMarkup(
#         inline_keyboard=[
#             [button, button2],
#             [button3]
#         ]
#     )
#     return ikm


# def media_inline():
#     button = InlineKeyboardButton(text="Instagram", url="https://www.instagram.com/shohruh_abdurahmon/")
#     button2 = InlineKeyboardButton(text="Telegram", url="https://t.me/shohruh_abdurahmon")
#     button3 = InlineKeyboardButton(text="Youtube", url="https://www.youtube.com/watch?v=9Q_8qOh_R2k&list=PLFCFt2GEe9fdmym_fAIG8FUNO6OJzhxFP")
#     button4 = InlineKeyboardButton(text="⬅️ Back", callback_data="back3")
#     ikm = InlineKeyboardMarkup(
#         inline_keyboard=[
#             [button, button2, button3],
#             [button4]
#         ]
#     )
#     return ikm


