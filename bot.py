import asyncio
import sqlite3

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from config import BOT_TOKEN, ADMIN_ID

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

db = sqlite3.connect("users.db")
cursor = db.cursor()
@dp.message(CommandStart())
async def start(message: Message):

    user = message.from_user.id

    cursor.execute("SELECT * FROM users WHERE user_id=?", (user,))
    check = cursor.fetchone()

    if check is None:
        cursor.execute(
            "INSERT INTO users(user_id, inviter, invites) VALUES(?,?,?)",
            (user, 0, 0)
        )
        db.commit()

    link = f"https://t.me/efimov_prize_bot?start={user}"

    cursor.execute(
        "SELECT invites FROM users WHERE user_id=?",
        (user,)
    )

    invites = cursor.fetchone()[0]

    await message.answer(
        f"🎉 Добро пожаловать!\n\n"
        f"🔗 Твоя ссылка:\n{link}\n\n"
        f"👥 Приглашено: {invites}"
  )
