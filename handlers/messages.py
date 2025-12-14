import asyncio
from aiogram import Router, F
from aiogram.types import Message
from aiogram.enums import ParseMode
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from deepseek_api import deepseek_client
from session_manager import session_manager
from config import config

router = Router()

class ChatStates(StatesGroup):
    waiting_for_answer = State()

@router.message(F.text)
async def handle_user_message(message: Message):

    
    
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action="typing"
    )
    
    user_id = message.from_user.id
    user_message = message.text
    
    
    session = session_manager.get_session(user_id)
    
    
    session.add_message("user", user_message)
    
   
    try:
        response = await deepseek_client.generate_response(
            message=user_message,
            system_message="Ты полезный AI-ассистент DeepSeek. Отвечай на русском языке.",
            history=session.history[:-1]  
        )
        
        
        session.add_message("assistant", response)
        
        
        if len(response) > 4000:
            parts = [response[i:i+4000] for i in range(0, len(response), 4000)]
            for part in parts:
                await message.answer(part, parse_mode=ParseMode.HTML)
                await asyncio.sleep(0.1)  
        else:
            await message.answer(response, parse_mode=ParseMode.HTML)
            
    except Exception as e:
        error_message = (
            "❌ <b>Произошла ошибка при обработке запроса</b>\n\n"
            "Пожалуйста, попробуйте:\n"
            "1. Переформулировать запрос\n"
            "2. Подождать несколько минут\n"
            "3. Использовать /clear для очистки истории\n\n"
            f"<code>Ошибка: {str(e)[:100]}</code>"
        )
        await message.answer(error_message, parse_mode=ParseMode.HTML)

