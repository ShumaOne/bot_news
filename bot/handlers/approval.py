from aiogram import Router, F, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from db.queries import update_post_status, add_approval, get_post_by_id
from services.publisher import publish_to_group

router = Router()

async def send_for_approval(bot, post_id: int, admin_ids: list):
    post = get_post_by_id(post_id)
    text = f"📝 Пост #{post_id}\n\n{post['text']}\n\nСтатус: ожидает утверждения"
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Одобрить и опубликовать", callback_data=f"approve_{post_id}")],
        [InlineKeyboardButton(text="Редактировать", callback_data=f"edit_{post_id}")],
        [InlineKeyboardButton(text="На доработку", callback_data=f"needs_revision_{post_id}")],
        [InlineKeyboardButton(text="Отклонить", callback_data=f"reject_{post_id}")]
    ])
    for admin_id in admin_ids:
        await bot.send_message(admin_id, text, reply_markup=kb)
    update_post_status(post_id, 'waiting_approval')

@router.callback_query(F.data.startswith("approve_"))
async def process_approval(callback: types.CallbackQuery):
    post_id = int(callback.data.split("_")[1])
    admin_id = callback.from_user.id

    post = get_post_by_id(post_id)
    if not post:
        await callback.answer("Пост не найден.")
        return
    
    update_post_status(post_id, 'approved')
    message_id = await publish_to_group(callback.bot, post['text'])
    if message_id:
        update_post_status(post_id, 'published', group_message_id=message_id)
        add_approval(post_id, admin_id, 'approved')
        await callback.message.edit_text(f"✅ Пост #{post_id} одобрен и опубликован.")
    else:
        await callback.message.answer("❌ Ошибка публикации, проверьте права бота.")