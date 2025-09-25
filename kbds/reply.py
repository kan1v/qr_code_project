from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.utils.keyboard import ReplyKeyboardBuilder

del_kbd = ReplyKeyboardRemove()

start_kbd = ReplyKeyboardBuilder()
phone_kbd = ReplyKeyboardBuilder()
profile_kbd = ReplyKeyboardBuilder()

start_kbd.add(
    KeyboardButton(text="Зарегестрироваться"),
    KeyboardButton(text="Информация")
)

phone_kbd.add(
    KeyboardButton(text="Отправить телефон", request_contact=True)
)

profile_kbd.add(
    KeyboardButton(text="Профиль"),
    KeyboardButton(text="Сгенерировать QR CODE"),
    KeyboardButton(text="Купить подписку"),
)