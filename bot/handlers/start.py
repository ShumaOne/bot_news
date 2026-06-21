from aiogram import Router, types
from aiogram.filters import CommandStart
from db.queries import get_user_by_telegram_id, add_user
from config import ADMIN_IDS, EDITOR_IDS

router = Router()

@router.message(CommandStart())
async def start_handler(message: types.Message):
    tg_id = message.from_user.id
    user = get_user_by_telegram_id(tg_id)
    if not user:
        if tg_id in map(int, ADMIN_IDS.split(',')):
            role = 'admin'
        elif tg_id in map(int, EDITOR_IDS.split(',')):
            role = 'editor'
        else:
            await message.answer("У вас нет доступа.")
            return
        add_user(tg_id, role, message.from_user.full_name)
        await message.answer(f"Доступ предоставлен как {role}.")
    else:
        await message.answer(f"С возвращением, ваша роль: {user['role']}")