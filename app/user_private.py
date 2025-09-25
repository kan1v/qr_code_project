from aiogram.filters import Command, CommandStart, or_f
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram import types, Router, F
from aiogram.fsm.state import StatesGroup, State

import qrcode

import logging

from kbds.reply import start_kbd, del_kbd, phone_kbd, profile_kbd

# Функция генерации qr_code

async def qr_code_generate(url):
    img = qrcode.make(url)
    await img


user_private_router = Router()

@user_private_router.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("Добро пожаловать в телеграмм бота для генерации вашего QR CODE\nДля генерации QR CODE вам нужно зарегестрироваться", reply_markup=start_kbd.as_markup(
        resize_keyboard=True,
        input_field_placeholder="Выбирите действие"
    ))

class RegistrationForm(StatesGroup):
    name = State()
    phone = State()

@user_private_router.message(or_f(Command('/register'), F.text == "Зарегестрироваться"))
async def register_cmd(message: types.Message, state:FSMContext):
    await state.set_state(RegistrationForm.name)
    await message.answer("Введите ваше Имя:", reply_markup=del_kbd)

@user_private_router.message(RegistrationForm.name)
async def process_name(message: types.Message, state:FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(RegistrationForm.phone)
    await message.answer("Отправьте номер телефона по кнопке ниже", reply_markup=phone_kbd.as_markup(
        resize_keyboard=True,
        input_field_placeholder="Нажмите кнопку"
    ))

@user_private_router.message(RegistrationForm.phone)
async def process_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer("Вы были успешно зарегестрированы", reply_markup=profile_kbd.as_markup(
        resize_keyboard=True,
        input_field_placeholder="Выбирите действие:"
    ))



