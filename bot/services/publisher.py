async def publish_to_group(bot, text: str) -> int:
    from config import GROUP_CHAT_ID
    try:
        msg = await bot.send_message(GROUP_CHAT_ID, text, disable_web_page_preview=True)
        return msg.message_id
    except Exception as e:
      
        return None