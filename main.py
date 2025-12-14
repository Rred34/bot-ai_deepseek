import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import config
import handlers.messages as messages
import handlers.commands as commands
from session_manager import session_manager
from deepseek_api import deepseek_client


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

async def on_startup():
    
    logger.info("Бот запускается...")
    logger.info(f"Используется модель: {config.MODEL}")
    asyncio.create_task(cleanup_sessions_periodically())

async def on_shutdown():
    
    logger.info("Бот останавливается...")
    await deepseek_client.close()

async def cleanup_sessions_periodically():
    
    while True:
        await asyncio.sleep(300)  
        session_manager.cleanup_expired()
        logger.debug("Проверка просроченных сессий выполнена")

async def main():
    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    dp.include_router(commands.router)
    dp.include_router(messages.router)
    await bot.delete_webhook(drop_pending_updates=True)
    logger.info("Бот успешно запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")