import asyncio
from aiogram import Bot, Dispatcher , F , types
from handler import setup_message_router



API_TOKEN = "7171508796:AAEJuKU6jBaV1KNuPBhp2-hlQ_LQCB9K1Vs"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()


async def on_startup(dispatcher: Dispatcher):
    await bot.send_message(chat_id="7396129761",
                           text="Bot ishga tushdi")



async def main():
    handler_router = setup_message_router()
    dp.include_router(handler_router)

    await bot.delete_webhook(drop_pending_updates=True)

    await on_startup(dp)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
