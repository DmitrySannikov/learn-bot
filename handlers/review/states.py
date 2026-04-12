from aiogram.fsm.state import State, StatesGroup


class ReviewStates(StatesGroup):
    in_review = State()
    waiting_type_answer = State()
    waiting_quality = State()
