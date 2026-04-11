from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

from database.models import add_word

router = Router()

SKIP_LABEL = "Пропустить"
CANCEL_LABEL = "Отмена"


class AddWordStates(StatesGroup):
    waiting_for_word = State()
    waiting_for_translation = State()
    waiting_for_example = State()


def _cancel_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=CANCEL_LABEL)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def _skip_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=SKIP_LABEL)], [KeyboardButton(text=CANCEL_LABEL)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


@router.message(Command("add"))
async def cmd_add(message: Message, state: FSMContext) -> None:
    await state.set_state(AddWordStates.waiting_for_word)
    await message.answer(
        "Введите английское слово или фразу:",
        reply_markup=_cancel_keyboard(),
    )


@router.message(AddWordStates.waiting_for_word)
async def process_word(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Добавление отменено.", reply_markup=ReplyKeyboardRemove())
        return

    if not text:
        await message.answer("Пожалуйста, введите слово.")
        return

    await state.update_data(word=text)
    await state.set_state(AddWordStates.waiting_for_translation)
    await message.answer(
        f"Слово: <b>{text}</b>\n\nВведите перевод на русский:",
        parse_mode="HTML",
        reply_markup=_cancel_keyboard(),
    )


@router.message(AddWordStates.waiting_for_translation)
async def process_translation(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Добавление отменено.", reply_markup=ReplyKeyboardRemove())
        return

    if not text:
        await message.answer("Пожалуйста, введите перевод.")
        return

    await state.update_data(translation=text)
    await state.set_state(AddWordStates.waiting_for_example)
    await message.answer(
        "Добавьте пример предложения (необязательно):",
        reply_markup=_skip_keyboard(),
    )


@router.message(AddWordStates.waiting_for_example)
async def process_example(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Добавление отменено.", reply_markup=ReplyKeyboardRemove())
        return

    example: str | None = None if text == SKIP_LABEL or not text else text

    data = await state.get_data()
    word = data["word"]
    translation = data["translation"]

    await add_word(
        user_id=message.from_user.id,  # type: ignore[union-attr]
        word=word,
        translation=translation,
        example=example,
    )

    await state.clear()

    lines = [
        "Слово добавлено!",
        "",
        f"EN: <b>{word}</b>",
        f"RU: {translation}",
    ]
    if example:
        lines.append(f"Пример: <i>{example}</i>")
    lines.append("")
    lines.append("Используйте /review, чтобы начать повторение.")

    await message.answer("\n".join(lines), parse_mode="HTML", reply_markup=ReplyKeyboardRemove())
