import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command

TOKEN = "8359480287:AAFu-t4VdBEV6s8Edf_N1hVLaV-pYyYzbkI"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_command(message: Message):
    await message.answer("Salom! Menga xohlagan narsani yuboring, men uni qaytaraman 🚀")

@dp.message(F.text)
async def echo_text(message: Message):
    await message.answer(message.text)

@dp.message(F.photo)
async def echo_photo(message: Message):
    await message.answer_photo(message.photo[-1].file_id, caption=message.caption)

@dp.message(F.video)
async def echo_video(message: Message):
    await message.answer_video(message.video.file_id, caption=message.caption)

@dp.message(F.audio)
async def echo_audio(message: Message):
    await message.answer_audio(message.audio.file_id, caption=message.caption)

@dp.message(F.voice)
async def echo_voice(message: Message):
    await message.answer_voice(message.voice.file_id)

@dp.message(F.animation)
async def echo_gif(message: Message):
    await message.answer_animation(message.animation.file_id, caption=message.caption)

@dp.message(F.sticker)
async def echo_sticker(message: Message):
    await message.answer_sticker(message.sticker.file_id)

@dp.message(F.document)
async def echo_document(message: Message):
    await message.answer_document(message.document.file_id, caption=message.caption)

@dp.message(F.location)
async def echo_location(message: Message):
    await message.answer_location(message.location.latitude, message.location.longitude)

@dp.message(F.contact)
async def echo_contact(message: Message):
    await message.answer_contact(message.contact.phone_number, message.contact.first_name)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
