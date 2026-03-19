import asyncio
import os
import requests
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")
GOOGLE_SCRIPT_URL = os.getenv("GOOGLE_SCRIPT_URL")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

class Form(StatesGroup):
    name = State()
    contact = State()
    request = State()

@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await message.answer("Привет! Как вас зовут?")
    await state.set_state(Form.name)

@dp.message(Form.name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Оставьте ваш контакт (телефон или username):")
    await state.set_state(Form.contact)

@dp.message(Form.contact)
async def process_contact(message: types.Message, state: FSMContext):
    await state.update_data(contact=message.text)
    await message.answer("Напишите ваш запрос:")
    await state.set_state(Form.request)

@dp.message(Form.request)
async def process_request(message: types.Message, state: FSMContext):
    data = await state.get_data()
    name = data['name']
    contact = data['contact']
    request_text = message.text

    # Отправка в Google Sheets через Apps Script Web App
    try:
        payload = {
            "name": name,
            "contact": contact,
            "request": request_text
        }
        response = requests.post(GOOGLE_SCRIPT_URL, json=payload)
        if response.status_code != 200:
            raise Exception(f"Status {response.status_code}")
    except Exception as e:
        await message.answer("Ошибка при сохранении заявки. Попробуйте позже.")
        print(f"Ошибка Google Sheets: {e}")
        await state.clear()
        return

    # Уведомление админу
    admin_text = f"Новая заявка!\nИмя: {name}\nКонтакт: {contact}\nЗапрос: {request_text}"
    try:
        await bot.send_message(ADMIN_ID, admin_text)
    except Exception as e:
        print(f"Ошибка отправки админу: {e}")

    await message.answer("Спасибо! Ваша заявка принята.")
    await state.clear()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
