import asyncio
import logging
import os
import sqlite3
from datetime import date

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN topilmadi!")

ADMIN_ID = 0

dp = Dispatcher()

# DATABASE
db = sqlite3.connect("uzmora.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    coins INTEGER DEFAULT 100,
    joined TEXT,
    last_bonus TEXT
)
""")

db.commit()


# MAIN MENU
def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🎮 O‘yinlar"),
                KeyboardButton(text="🛍 Savdo")
            ],
            [
                KeyboardButton(text="🔨 Auksion"),
                KeyboardButton(text="🛠 Xizmatlar")
            ],
            [
                KeyboardButton(text="👤 Profil"),
                KeyboardButton(text="🏆 Reyting")
            ],
            [
                KeyboardButton(text="🎁 Kunlik bonus"),
                KeyboardButton(text="💰 Coin hamyoni")
            ],
            [
                KeyboardButton(text="📞 Admin bilan aloqa")
            ]
        ],
        resize_keyboard=True
    )


def back_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅️ Bosh menyu",
                    callback_data="home"
                )
            ]
        ]
    )


# REGISTER USER
def register_user(user):
    cursor.execute(
        "SELECT user_id FROM users WHERE user_id=?",
        (user.id,)
    )

    if not cursor.fetchone():
        cursor.execute(
            """INSERT INTO users
            (user_id, username, coins, joined)
            VALUES (?, ?, 100, ?)""",
            (user.id, user.username or "User", str(date.today()))
        )
        db.commit()


# START
@dp.message(CommandStart())
async def start(message: Message):
    register_user(message.from_user)

    await message.answer(
        "🌟 <b>UzMora platformasiga xush kelibsiz!</b>\n\n"
        "🚀 Barcha xizmatlar bir joyda!\n"
        "🎮 O‘yinlar | 🛍 Savdo | 🔨 Auksion\n\n"
        "💎 UzMora bilan imkoniyatlar cheksiz!",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# HOME
@dp.callback_query(F.data == "home")
async def home(call: CallbackQuery):
    await call.message.answer(
        "🏠 Bosh menyu",
        reply_markup=main_menu()
    )
    await call.answer()


# GAMES
@dp.message(F.text == "🎮 O‘yinlar")
async def games(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="♟ Shashka",
                    callback_data="checkers"
                )
            ],
            [
                InlineKeyboardButton(
                    text="♟ Shaxmat",
                    callback_data="chess"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🎲 Tasodifiy o‘yin",
                    callback_data="random_game"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Orqaga",
                    callback_data="home"
                )
            ]
        ]
    )

    await message.answer(
        "🎮 <b>O‘YINLAR MARKAZI</b>\n\n"
        "O‘zingizga yoqqan o‘yinni tanlang!",
        reply_markup=keyboard,
        parse_mode="HTML"
    )


@dp.callback_query(F.data.in_([
    "checkers", "chess", "random_game"
]))
async def game_select(call: CallbackQuery):
    names = {
        "checkers": "Shashka",
        "chess": "Shaxmat",
        "random_game": "Tasodifiy o‘yin"
    }

    await call.message.answer(
        f"🎮 {names[call.data]}\n\n"
        "Ushbu o‘yin
