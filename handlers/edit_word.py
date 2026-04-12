"""Edit word handler.

Flow:
1. /edit → paginated inline list of the user's words; tap one to select it.
2. Bot shows the current values and inline buttons for which field to edit
   (Word / Translation / Example / Tags).
3. User types the new value; bot saves and confirms.
"""

from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

from database.models import count_words, get_all_words, get_word_by_id, update_word

router = Router()

PAGE_SIZE = 8


class EditStates(StatesGroup):
    choosing_word = State()
    choosing_field = State()
    entering_value = State()


# ── keyboards ──────────────────────────────────────────────────────────────────


def _word_list_markup(words: list, offset: int, total: int) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    for w in words:
        rows.append(
            [
                InlineKeyboardButton(
                    text=f"{w.word} — {w.translation}",
                    callback_data=f"edit:select:{w.id}",
                )
            ]
        )
    nav: list[InlineKeyboardButton] = []
    if offset > 0:
        nav.append(
            InlineKeyboardButton(text="◀️ Back", callback_data=f"edit:page:{offset - PAGE_SIZE}")
        )
    if offset + PAGE_SIZE < total:
        nav.append(
            InlineKeyboardButton(text="Next ▶️", callback_data=f"edit:page:{offset + PAGE_SIZE}")
        )
    if nav:
        rows.append(nav)
    rows.append([InlineKeyboardButton(text="Cancel", callback_data="edit:cancel")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def _field_markup(word_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Word", callback_data=f"edit:field:{word_id}:word"),
                InlineKeyboardButton(
                    text="Translation", callback_data=f"edit:field:{word_id}:translation"
                ),
            ],
            [
                InlineKeyboardButton(text="Example", callback_data=f"edit:field:{word_id}:example"),
                InlineKeyboardButton(text="Tags", callback_data=f"edit:field:{word_id}:tags"),
            ],
            [InlineKeyboardButton(text="Cancel", callback_data="edit:cancel")],
        ]
    )


# ── /edit command ──────────────────────────────────────────────────────────────


@router.message(Command("edit"))
async def cmd_edit(message: Message, state: FSMContext) -> None:
    user_id = message.from_user.id  # type: ignore[union-attr]
    total = await count_words(user_id)

    if total == 0:
        await message.answer("You have no words yet. Add some with /add.")
        return

    await state.set_state(EditStates.choosing_word)
    await _send_word_list(message, user_id, offset=0)


async def _send_word_list(
    target: Message | CallbackQuery,
    user_id: int,
    offset: int,
) -> None:
    total = await count_words(user_id)
    page = await get_all_words(user_id, offset=offset, limit=PAGE_SIZE)
    start = offset + 1
    end = offset + len(page)
    header = f"<b>Select a word to edit</b> ({start}–{end} of {total}):"
    markup = _word_list_markup(page, offset, total)

    if isinstance(target, Message):
        await target.answer(header, parse_mode="HTML", reply_markup=markup)
    else:
        await target.message.edit_text(header, parse_mode="HTML", reply_markup=markup)  # type: ignore[union-attr]


# ── Pagination ─────────────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("edit:page:"))
async def handle_edit_page(cq: CallbackQuery) -> None:
    await cq.answer()
    offset = int(cq.data.split(":")[2])  # type: ignore[union-attr]
    await _send_word_list(cq, cq.from_user.id, offset=offset)


# ── Word selected ──────────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("edit:select:"))
async def handle_edit_select(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    word_id = int(cq.data.split(":")[2])  # type: ignore[union-attr]
    user_id = cq.from_user.id

    word = await get_word_by_id(word_id, user_id)
    if word is None:
        await cq.message.answer("Word not found.")  # type: ignore[union-attr]
        await state.clear()
        return

    await state.update_data(edit_word_id=word_id)
    await state.set_state(EditStates.choosing_field)

    lines = [
        f"<b>{word.word}</b>",
        f"Translation: {word.translation}",
    ]
    if word.example:
        lines.append(f"Example: <i>{word.example}</i>")
    if word.tags:
        lines.append(f"Tags: {word.tags}")
    lines.append("")
    lines.append("Which field do you want to edit?")

    await cq.message.answer(  # type: ignore[union-attr]
        "\n".join(lines), parse_mode="HTML", reply_markup=_field_markup(word_id)
    )


# ── Field selected ─────────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("edit:field:"))
async def handle_edit_field(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    parts = cq.data.split(":")  # edit:field:<word_id>:<field>
    word_id = int(parts[2])
    field = parts[3]

    await state.update_data(edit_word_id=word_id, edit_field=field)
    await state.set_state(EditStates.entering_value)

    prompts = {
        "word": "Enter the new English word/phrase:",
        "translation": "Enter the new translation:",
        "example": "Enter the new example sentence (or send a dash — to clear it):",
        "tags": "Enter new tags (comma-separated), or send a dash — to clear:",
    }
    await cq.message.answer(prompts.get(field, "Enter the new value:"))  # type: ignore[union-attr]


# ── Value entered ──────────────────────────────────────────────────────────────


@router.message(EditStates.entering_value)
async def handle_edit_value(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()
    if not text:
        await message.answer("Please enter a value.")
        return

    data = await state.get_data()
    word_id: int = data["edit_word_id"]
    field: str = data["edit_field"]
    user_id = message.from_user.id  # type: ignore[union-attr]

    clear_value = text in ("—", "-")

    if field in ("example", "tags"):
        # Empty string signals "clear to NULL" via update_word's sentinel logic.
        kwargs: dict = {field: "" if clear_value else text}
    else:
        # word / translation cannot be cleared; ignore the dash convention.
        kwargs = {field: text}

    saved = await update_word(word_id, user_id, **kwargs)
    await state.clear()

    if saved:
        await message.answer(
            f"<b>{field.capitalize()}</b> updated successfully.",
            parse_mode="HTML",
        )
    else:
        await message.answer("Could not update the word. It may have been deleted.")


# ── Cancel ─────────────────────────────────────────────────────────────────────


@router.callback_query(F.data == "edit:cancel")
async def handle_edit_cancel(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    await state.clear()
    await cq.message.answer("Edit cancelled.")  # type: ignore[union-attr]
