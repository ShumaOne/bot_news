import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN, DATABASE_PATH
from db.models import init_db
from handlers.start import router as start_router
from handlers.new_post import router as new_post_router
from handlers.approval import router as approval_router
from handlers.history import router as history_router

async def main():
    init_db(DATABASE_PATH)

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(new_post_router)
    dp.include_router(approval_router)
    dp.include_router(history_router)

    print("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())