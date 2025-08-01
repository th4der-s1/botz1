import logging
import random
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.utils import executor
import asyncio
import os

# 🔧 Указываем токен бота
API_TOKEN = '8353031717:AAFkxiVrToQJ1rGgVwAD4liow0YRfpbQe-M'  # ← Вставьте сюда токен бота

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Создание объектов бота и диспетчера
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# 📁 Путь к файлу с ID пользователей
USERS_FILE = "users.txt"

# ✅ Функция для сохранения ID пользователя
def save_user(user_id: int):
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            f.write("")
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        users = f.read().splitlines()
    if str(user_id) not in users:
        with open(USERS_FILE, "a", encoding="utf-8") as f:
            f.write(f"{user_id}\n")

# 🔹 Обработка команды /start
@dp.message_handler(commands=["start"])
async def send_welcome(message: Message):
    save_user(message.from_user.id)
    await message.answer("👋 Привет! Я простой бот. Используй команду /random чтобы получить случайное число.")

# 🔹 Обработка команды /random
@dp.message_handler(commands=["random"])
async def send_random(message: Message):
    number = random.randint(1, 100)
    await message.answer(f"🎲 Твоё случайное число: {number}")

# 🚀 Запуск бота
if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
