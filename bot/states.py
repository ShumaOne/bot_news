from aiogram.fsm.state import State, StatesGroup

class NewsFlow(StatesGroup):
    waiting_for_svodka = State()
    waiting_for_fixes = State()