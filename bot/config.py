import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")

def get_admin_ids():
    return [int(uid) for uid in os.getenv("ADMIN_IDS", "").split(",") if uid]

def get_editor_ids():
    return [int(uid) for uid in os.getenv("EDITOR_IDS", "").split(",") if uid]

DATABASE_PATH = os.getenv("DATABASE_PATH", "news_bot.db")