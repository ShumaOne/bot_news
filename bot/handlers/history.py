from aiogram import Router, types
from aiogram.filters import Command
from db.queries import get_connection

router = Router()

@router.message(Command("status"))
async def cmd_status(message: types.Message):
    
    with get_connection() as conn:
        cur = conn.execute(
            "SELECT id, status, created_at FROM posts WHERE status != 'published' ORDER BY created_at DESC LIMIT 10"
        )
        rows = cur.fetchall()
        if not rows:
            await message.answer("Нет активных черновиков или ожидающих постов.")
            return
        lines = ["📋 Текущие посты:"]
        for post_id, status, created in rows:
            lines.append(f"#{post_id} – {status} (создан {created})")
        await message.answer("\n".join(lines))

@router.message(Command("history"))
async def cmd_history(message: types.Message):
    with get_connection() as conn:
        cur = conn.execute(
            "SELECT id, status, published_at FROM posts WHERE status = 'published' ORDER BY published_at DESC LIMIT 10"
        )
        rows = cur.fetchall()
        if not rows:
            await message.answer("Опубликованных постов пока нет.")
            return
        lines = ["📚 Последние публикации:"]
        for post_id, status, pub_date in rows:
            lines.append(f"#{post_id} – опубликован {pub_date}")
        await message.answer("\n".join(lines))