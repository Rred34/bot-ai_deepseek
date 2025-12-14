import os
from dotenv import load_dotenv

load_dotenv("example.env")

class Config:
    
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    if not BOT_TOKEN:
        raise ValueError("❌ BOT_TOKEN не найден в .env файле!")
    if not DEEPSEEK_API_KEY:
        raise ValueError("❌ DEEPSEEK_API_KEY не найден в .env файле!")
    
    
    DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"
    MODEL = "deepseek-chat"
    MAX_TOKENS = 2000
    TEMPERATURE = 0.7
    
    
    MAX_HISTORY_LENGTH = 10
    SESSION_TIMEOUT = 1800
    
    
    @staticmethod
    def get_admin_ids():
        admin_ids_str = os.getenv("ADMIN_IDS", "")
        if not admin_ids_str:
            return []
        ids = []
        for admin_id in admin_ids_str.split(","):
            try:
                ids.append(int(admin_id.strip()))
            except ValueError:
                continue
        return ids

config = Config()