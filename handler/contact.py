from aiogram import types, Router, F
from aiogram.types import FSInputFile
from keyboard.default_keyboard import main_keyboard
from keyboard.inline_keyboard import contact_inline

router = Router()

video = "https://ik.imagekit.io/ycasjfut6/havass.jpg?updatedAt=1758981441763"

@router.message(F.text == "📞 Kontaktlar")
async def send_message(message: types.Message):
    # video = FSInputFile("media/video.mp4")
    await message.answer_video(video=video,
                               caption="""🤝Для связи:
☎️Контакты +998 71 205 95 95
📩Электронная почта havas_uz@mail.rux    """,
                               reply_markup = contact_inline())
