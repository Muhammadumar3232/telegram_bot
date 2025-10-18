from aiogram import types, Router, F
from aiogram.types import FSInputFile



router = Router()


rasm = "https://ik.imagekit.io/ycasjfut6/havasss.jpg?updatedAt=1759566320989"

@router.message(F.text == "start")
async def send_message(message: types.Message):
    await message.answer_photo(photo=rasm,
                               caption="""Приветствую Вас, я HR-бот Havas

🤖Я:
- расскажу Вам о компании и о преимуществах работы у нас;
- помогу найти актуальные вакансии и заполнить анкету.

_______________________________________

Xush kelibsiz, men HR-bot Havas

🤖Men:
- sizga kompaniya haqida va biz bilan ishlashning afzalliklari haqida gapirib beraman;
- mavjud vakansiyalarni topishga va so'rovnomani to'ldirishga yordam beraman.""")