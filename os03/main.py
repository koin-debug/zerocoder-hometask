import asyncio
import logging

from aiogram import Bot, Dispatcher, types

# Включаем логирование, чтобы видеть статус работы и ошибки
logging.basicConfig(level=logging.INFO)

# Токен, полученный от @BotFather
BOT_TOKEN = ""

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Хэндлер без фильтров — реагирует абсолютно на любое входящее сообщение
@dp.message()
async def reply_all(message: types.Message):
    await message.answer("этот бот лежит на локальном сервере с автозапуском")

async def main():
    # Пропускаем накопившиеся за время простоя сообщения и запускаем поллинг
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())