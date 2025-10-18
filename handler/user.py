from aiogram import Router, F, types
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext

from states.user import User

router = Router()


@router.message(F.text == "User")
async def user_state(message: types.Message, state: FSMContext):
    await message.answer("Ismizi kiriting: ")
    await state.set_state(User.name)


@router.message(StateFilter(User.name))
async def user_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer(("Nomerizi kiriting: "))
    await state.set_state(User.phone_number)

@router.message(StateFilter(User.phone_number))
async def user_name(message: types.Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    await message.answer(("Qanday muammo kuzatilinyabdi: "))
    await state.set_state(User.help)

# @router.message(StateFilter(User.name))
# async def user_name(message: types.Message, state: FSMContext):
#     await state.update_data(name=message.text)
#     await message.answer(("Nomerizi kiriting: "))
#     await state.set_state(User.phone_number)

@router.message(StateFilter(User.help))
async def user_help(message: types.Message, state: FSMContext):
    await state.update_data(help=message.text)
    data = await state.get_data()
    name = data.get("name")
    phone_number = data.get("phone_number")

    await message.answer(f"Ism : {name}")