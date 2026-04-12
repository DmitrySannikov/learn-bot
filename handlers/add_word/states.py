from aiogram.fsm.state import State, StatesGroup


class AddWordStates(StatesGroup):
    waiting_for_word = State()
    waiting_for_suggestion = State()
    waiting_for_translation = State()
    waiting_for_example = State()
    waiting_for_tags = State()
