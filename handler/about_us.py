from aiogram import types, Router, F
from aiogram.types import FSInputFile
from keyboard.default_keyboard import bizhaqimizda_keyboard


router = Router()

video = "https://ik.imagekit.io/ycasjfut6/havas.mp4?updatedAt=1758980856876"

rasm = "https://ik.imagekit.io/ycasjfut6/havasss.jpg?updatedAt=1759566320989"

@router.message(F.text == "🏢 Biz haqimizda")
async def send_message(message: types.Message):
    # video = FSInputFile("media/video.mp4")
    await message.answer_video(video=video,
                               caption="""🌠HAVAS

📌СЕТЬ ДИСКАУНТЕРОВ "У ДОМА"
Мы предлагаем нашим покупателям качественные продукты по выгодной цене. В наших магазинах представлены товары известных мировых и локальных брендов, а также товары собственного производства.""",
                               reply_markup=bizhaqimizda_keyboard())

@router.message(F.text == "🔰 Chegirma")
async def send_message(message: types.Message):
    # video = FSInputFile("media/video.mp4")
    await message.answer_image(image=rasm,
                               caption="""Дискаунтер — это выгодный для потребителей формат магазинов, в котором продаются товары по цене ниже обычной

В дискаунтере низкие цены достигаются за счет снижения издержек, многофункциональности персонала и лучших условий с поставщиками

Для удобства посетителей, ассортимент подбирается таким образом, что на полках всегда можно найти все самое необходимое

Сеть дискаунтеров Havas еще удобна и тем, что расположена рядом с потребителями. Можно совершать выгодные покупки недалеко от дома""")