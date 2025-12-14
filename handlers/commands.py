from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, CommandStart
from aiogram.enums import ParseMode

from deepseek_api import deepseek_client
from session_manager import session_manager
from keyboard.keyboard import main_keyboard
from config import config

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    welcome_text = (
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Я — AI-ассистент на основе DeepSeek.\n"
        "Просто напиши мне сообщение, и я отвечу!\n\n"
        "✨ <b>Доступные команды:</b>\n"
        "/start - Начать работу\n"
        "/help - Помощь\n"
        "/clear - Очистить историю\n"
        "/info - Информация о боте\n"
    )
    
    await message.answer(
        welcome_text,
        parse_mode=ParseMode.HTML,
        reply_markup=main_keyboard()
    )
@router.callback_query(F.data == "start")
async def start_callback(callback:CallbackQuery):
    await cmd_start(callback.message)
    await callback.answer()
     
     
   
@router.message(Command("help"))
async def cmd_help(message: Message):
    help_text = (
        "📚 <b>Помощь по боту</b>\n\n"
        "• <b>Основное:</b> Просто напишите мне — я отвечу!\n"
        "• <b>История:</b> Я помню последние 10 сообщений\n"
        "• <b>Очистка:</b> /clear — очистить историю\n"
        "⚙️ <b>Настройки:</b>\n"
        f"• Текущая модель: <code>{config.MODEL}</code>\n"
        f"• Лимит истории: {config.MAX_HISTORY_LENGTH} пар сообщений\n"
        f"• Таймаут сессии: {config.SESSION_TIMEOUT // 60} минут\n\n"
        
        "⚠️ <b>Ограничения:</b>\n"
        "• Бесплатно: 1000 запросов в месяц\n"
        "• Максимальная длина ответа: 4000 символов\n"
        "• История автоматически очищается после 30 минут неактивности"
    )
    
    await message.answer(help_text, parse_mode=ParseMode.HTML)

@router.callback_query(F.data == "help")
async def help_query_callback(callback:CallbackQuery):
    await cmd_help(callback.message)
    await callback.answer()

@router.message(Command("clear"))
async def cmd_clear(message: Message):
    session_manager.clear_session(message.from_user.id)
    await message.answer("✅ История диалога очищена!")


@router.message(Command("info"))
async def cmd_info(message: Message):
    info_text = (
        "🤖 <b>Информация о боте</b>\n\n"
        "• <b>Платформа:</b> DeepSeek API\n"
        "• <b>Бесплатный лимит:</b> 1000 запросов/месяц\n"
        "• <b>Модель по умолчанию:</b> deepseek-chat\n"
        "• <b>Контекстное окно:</b> 128K токенов\n"
        "• <b>Поддержка языков:</b> Русский, Английский и другие\n\n"
        "🔗 <b>Ссылки:</b>\n"
        "• <a href='https://platform.deepseek.com/'>DeepSeek Platform</a>\n"
        "• <a href='https://github.com/Rred34/bot-ai_deepseek.git'>Исходный код</a>"
    )
    
    await message.answer(info_text, parse_mode=ParseMode.HTML, disable_web_page_preview=True)

@router.callback_query(F.data == "info")
async def help_query_callback(callback:CallbackQuery):
    await cmd_info(callback.message)
    await callback.answer()


@router.callback_query(F.data == "clear")
async def process_clear_callback(callback: CallbackQuery):
    session_manager.clear_session(callback.from_user.id)
    await callback.answer("История очищена!")
    await callback.message.edit_text("✅ История диалога очищена!")



