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
    args = message.text.split()

    cursor.execute("SELECT * FROM users WHERE user_id=?", (user,))
    check = cursor.fetchone()

    if check is None:

        inviter = 0

        if len(args) > 1:
            try:
                inviter = int(args[1])

                if inviter != user:

                    cursor.execute(
                        "UPDATE users SET invites = invites + 1 WHERE user_id=?",
                        (inviter,)
                    )

            except:
                inviter = 0

        cursor.execute(
            "INSERT INTO users(user_id, inviter, invites) VALUES(?,?,?)",
            (user, inviter, 0)
        )

        db.commit()

    cursor.execute(
        "SELECT invites FROM users WHERE user_id=?",
        (user,)
    )

    invites = cursor.fetchone()[0]

    link = f"https://t.me/efimov_prize_bot?start={user}"

    await message.answer(
        f"""🎉 Добро пожаловать!

🔗 Ваша ссылка:

{link}

👥 Приглашено: {invites}

🏆 Призы:

🥇5000 ₸
🥈2500 ₸
🥉1500 ₸
"""
    )
    @dp.message(Command("top"))
async def top(message: Message):

    cursor.execute("""
    SELECT user_id, invites
    FROM users
    ORDER BY invites DESC
    LIMIT 10
    """)

    users = cursor.fetchall()

    text = "🏆 ТОП 10\n\n"

    for i, user in enumerate(users, start=1):
        text += f"{i}. ID: {user[0]} — {user[1]} приглашений\n"

    await message.answer(text)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
