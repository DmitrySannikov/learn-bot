from aiogram.fsm.state import State, StatesGroup


class GrammarStates(StatesGroup):
    choosing_level = State()
    browsing_topics = State()
    reading_lesson = State()
    doing_exercises = State()
