from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command

from states import NewsFlow
from helpers import split_svodka, parse_news_block
from services.checker import check_news_item
from services.post_formatter import format_post
from db.queries import create_post, get_user_by_telegram_id
from .approval import send_for_approval  

router = Router()

@router.message(Command("new_post"))
async def cmd_new_post(message: types.Message, state: FSMContext):
    user = get_user_by_telegram_id(message.from_user.id)
    if not user or user['role'] not in ('editor', 'admin'):
        await message.answer("Недостаточно прав для создания поста.")
        return
    await message.answer("Пришлите новостную сводку (текстом). Бот разберёт её на новости и проверит.")
    await state.set_state(NewsFlow.waiting_for_svodka)

@router.message(NewsFlow.waiting_for_svodka)
async def process_svodka(message: types.Message, state: FSMContext):
    text = message.text
    if not text:
        await message.answer("Пожалуйста, отправьте текстовое сообщение.")
        return

    user = get_user_by_telegram_id(message.from_user.id)
    blocks = split_svodka(text)
    all_ready = True
    prepared_news = []

    for block in blocks:
        parsed = parse_news_block(block)
       
        raw = block
        status, remarks = check_news_item(raw, 
                                          title=parsed.get('title', ''),
                                          date_str=parsed.get('date', ''),
                                          place=parsed.get('place', ''),
                                          source_link=parsed.get('source_link', ''))
        parsed['status'] = status
        parsed['remarks'] = remarks
        prepared_news.append(parsed)
        if status != 'ready':
            all_ready = False

    
    report_lines = []
    for i, n in enumerate(prepared_news, 1):
        title = n.get('title', f'Новость {i}')
        if n['status'] == 'ready':
            report_lines.append(f"✅ {title} – готово")
        else:
            report_lines.append(f"⚠️ {title} – {n['status']}")
            for r in n['remarks']:
                report_lines.append(f"    • {r}")
    await message.answer("\n".join(report_lines))

    if all_ready:
       
        post_text = format_post(prepared_news)
        post_id = create_post(user['id'], post_text)
        await state.clear()
       
        await send_for_approval(message.bot, post_id, [123456789])  # админы из конфига
        await message.answer("Пост сформирован и отправлен на утверждение.")
    else:
        
        await state.update_data(news=prepared_news)
        await message.answer("Есть замечания. Исправьте и отправьте сводку заново или используйте /new_post.")
        await state.clear()  