 import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎮 O‘yinlar"),
             KeyboardButton(text="🛍 Savdo")],
            [KeyboardButton(text="🔨 Auksion"),
             KeyboardButton(text="💎 Coin hamyon")],
            [KeyboardButton(text="👤 Profilim"),
             KeyboardButton(text="🏆 Reyting")],
            [KeyboardButton(text="🎁 Bonuslar"),
             KeyboardButton(text="📞 Yordam")]
        ],
        resize_keyboard=True
    )


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🌟 Assalomu alaykum!\n\n"
        "UzMora platformasiga xush kelibsiz!\n"
        "Barcha xizmatlar bir joyda.",
        reply_markup=main_menu()
    )


async def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN topilmadi!")

    bot = Bot(token=TOKEN)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
