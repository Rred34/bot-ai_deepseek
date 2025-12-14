from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
def main_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Сделать запрос", callback_data="start")],
            [InlineKeyboardButton(text="Помощь", callback_data="help")],
            [InlineKeyboardButton(text="Очистить историю", callback_data="clear")],
            [InlineKeyboardButton(text="Информация", callback_data="info")],
        ]
    )