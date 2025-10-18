from aiogram.fsm.state import State, StatesGroup


class User(StatesGroup):
    name = State()
    phone_number = State()
    help = State()