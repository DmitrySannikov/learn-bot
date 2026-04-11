from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    Message,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
)

from database.models import add_word, upsert_user
from services.dictionary import lookup

router = Router()

SKIP_LABEL = "Skip"
CANCEL_LABEL = "Cancel"


class AddWordStates(StatesGroup):
    waiting_for_word = State()
    waiting_for_suggestion = State()
    waiting_for_translation = State()
    waiting_for_example = State()
    waiting_for_tags = State()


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


def _suggestion_markup(translation: str, example: str | None) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = [
        [InlineKeyboardButton(text=f'Use "{translation}"', callback_data="suggest:use")],
        [InlineKeyboardButton(text="Enter my own translation", callback_data="suggest:own")],
    ]
    if example:
        rows.insert(
            1,
            [InlineKeyboardButton(
                text=f'Also use example: "{example[:40]}{"…" if len(example) > 40 else ""}"',
                callback_data="suggest:use_example",
            )],
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)


# ── /add command ──────────────────────────────────────────────────────────────


@router.message(Command("add"))
async def cmd_add(message: Message, state: FSMContext) -> None:
    await upsert_user(message.from_user.id)  # type: ignore[union-attr]
    await state.set_state(AddWordStates.waiting_for_word)
    await message.answer(
        "Enter the English word or phrase:",
        reply_markup=_cancel_keyboard(),
    )


@router.message(AddWordStates.waiting_for_word)
async def process_word(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Cancelled.", reply_markup=ReplyKeyboardRemove())
        return

    if not text:
        await message.answer("Please enter a word.")
        return

    await state.update_data(word=text)

    # Look up a translation and example suggestion in parallel
    await message.answer(f"Looking up <b>{text}</b>…", parse_mode="HTML")
    translation, example = await lookup(text)

    if translation:
        await state.update_data(
            suggested_translation=translation,
            suggested_example=example,
        )
        await state.set_state(AddWordStates.waiting_for_suggestion)
        hint = f"Suggested translation: <b>{translation}</b>"
        if example:
            hint += f"\nExample: <i>{example}</i>"
        await message.answer(
            hint,
            parse_mode="HTML",
            reply_markup=_suggestion_markup(translation, example),
        )
    else:
        await state.set_state(AddWordStates.waiting_for_translation)
        await message.answer(
            f"Word: <b>{text}</b>\n\nEnter the translation:",
            parse_mode="HTML",
            reply_markup=_cancel_keyboard(),
        )


# ── Suggestion callbacks ───────────────────────────────────────────────────────


@router.callback_query(F.data == "suggest:use")
async def suggest_use(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    data = await state.get_data()
    translation = data.get("suggested_translation", "")
    await state.update_data(translation=translation)
    await state.set_state(AddWordStates.waiting_for_example)
    await cq.message.answer(  # type: ignore[union-attr]
        "Add an example sentence (optional):",
        reply_markup=_skip_keyboard(),
    )


@router.callback_query(F.data == "suggest:use_example")
async def suggest_use_example(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    data = await state.get_data()
    await state.update_data(
        translation=data.get("suggested_translation", ""),
        example=data.get("suggested_example"),
    )
    await state.set_state(AddWordStates.waiting_for_tags)
    await cq.message.answer(  # type: ignore[union-attr]
        "Add tags (comma-separated, e.g. <i>business, travel</i>) or skip:",
        parse_mode="HTML",
        reply_markup=_skip_keyboard(),
    )


@router.callback_query(F.data == "suggest:own")
async def suggest_own(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    data = await state.get_data()
    await state.set_state(AddWordStates.waiting_for_translation)
    await cq.message.answer(  # type: ignore[union-attr]
        f"Word: <b>{data.get('word', '')}</b>\n\nEnter your translation:",
        parse_mode="HTML",
        reply_markup=_cancel_keyboard(),
    )


@router.message(AddWordStates.waiting_for_suggestion)
async def suggestion_text_fallback(message: Message, state: FSMContext) -> None:
    """Treat any typed text while suggestion buttons are shown as a manual translation."""
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Cancelled.", reply_markup=ReplyKeyboardRemove())
        return

    if not text:
        await message.answer("Please tap one of the buttons above, or type your own translation.")
        return

    # Use typed text as the translation and move on.
    await state.update_data(translation=text)
    await state.set_state(AddWordStates.waiting_for_example)
    await message.answer(
        "Add an example sentence (optional):",
        reply_markup=_skip_keyboard(),
    )


# ── FSM steps ─────────────────────────────────────────────────────────────────


@router.message(AddWordStates.waiting_for_translation)
async def process_translation(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Cancelled.", reply_markup=ReplyKeyboardRemove())
        return

    if not text:
        await message.answer("Please enter a translation.")
        return

    await state.update_data(translation=text)
    await state.set_state(AddWordStates.waiting_for_example)
    await message.answer(
        "Add an example sentence (optional):",
        reply_markup=_skip_keyboard(),
    )


@router.message(AddWordStates.waiting_for_example)
async def process_example(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Cancelled.", reply_markup=ReplyKeyboardRemove())
        return

    example: str | None = None if text == SKIP_LABEL or not text else text
    await state.update_data(example=example)
    await state.set_state(AddWordStates.waiting_for_tags)
    await message.answer(
        "Add tags (comma-separated, e.g. <i>business, travel</i>) or skip:",
        parse_mode="HTML",
        reply_markup=_skip_keyboard(),
    )


@router.message(AddWordStates.waiting_for_tags)
async def process_tags(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text == CANCEL_LABEL:
        await state.clear()
        await message.answer("Cancelled.", reply_markup=ReplyKeyboardRemove())
        return

    tags: str | None = None
    if text and text != SKIP_LABEL:
        tags = ", ".join(t.strip() for t in text.split(",") if t.strip())

    data = await state.get_data()
    word = data["word"]
    translation = data["translation"]
    example = data.get("example")

    await add_word(
        user_id=message.from_user.id,  # type: ignore[union-attr]
        word=word,
        translation=translation,
        example=example,
        tags=tags,
    )

    await state.clear()

    lines = [
        "Word added!",
        "",
        f"EN: <b>{word}</b>",
        f"Translation: {translation}",
    ]
    if example:
        lines.append(f"Example: <i>{example}</i>")
    if tags:
        lines.append(f"Tags: {tags}")
    lines += ["", "Use /review to start a review session."]

    await message.answer("\n".join(lines), parse_mode="HTML", reply_markup=ReplyKeyboardRemove())
