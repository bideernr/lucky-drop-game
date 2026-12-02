import asyncio
import os
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

# Берем настройки безопасности из облака
BOT_TOKEN = os.getenv("BOT_TOKEN", "ВАШ_ТОКЕН")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://vercel.com")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    welcome_text = (
        f"💎 **ДОБРО ПОЖАЛОВАТЬ В LUCKY DROP!** 💎\n\n"
        f"Привет, {message.from_user.first_name}! Ваша игровая коллекционная платформа готова.\n\n"
        f"📦 **В этой версии доступны:**\n"
        f"• 25 уникальных кейсов (от Starter до Exclusive)\n"
        f"• Бесплатные открытия за внутриигровые очки\n"
        f"• Личный инвентарь предметов прямо в приложении\n\n"
        f"Нажмите кнопку ниже, чтобы запустить Mini App и начать открывать кейсы!"
    )
    
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎮 Играть в LUCKY DROP", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    
    await message.answer(welcome_text, reply_markup=kb, parse_mode="Markdown")

async def main():
    print("Бэкэнд Lucky Drop запущен успешно!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
