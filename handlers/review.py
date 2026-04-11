"""Review handler: spaced-repetition quiz with two modes.

- Multiple choice: show English word, pick Russian translation from 4 options.
- Type answer:     show English word, user types Russian translation (fuzzy match).

Modes alternate per session to keep practice varied.
"""

from __future__ import annotations

import random
from typing import Optional

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    ReplyKeyboardRemove,
)
from rapidfuzz import fuzz

from database.models import (
    Word,
    get_due_words,
    get_random_translations,
    get_word_by_id,
    update_word_review,
)
from services.srs import process_answer

router = Router()

FUZZY_THRESHOLD = 75  # % similarity required for type-answer mode


class ReviewStates(StatesGroup):
    in_review = State()
    waiting_type_answer = State()


# ── helpers ──────────────────────────────────────────────────────────────────


def _stop_markup() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Остановить", callback_data="review:stop")]]
    )


def _choice_markup(options: list[str], word_id: int) -> InlineKeyboardMarkup:
    # Use index instead of full text to stay within Telegram's 64-byte callback_data limit.
    buttons = [
        [InlineKeyboardButton(text=opt, callback_data=f"review:choice:{word_id}:{i}")]
        for i, opt in enumerate(options)
    ]
    buttons.append([InlineKeyboardButton(text="Остановить", callback_data="review:stop")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


async def _send_question(
    message_or_cq: Message | CallbackQuery,
    state: FSMContext,
    word: Word,
    mode: str,
    question_num: int,
    total: int,
) -> None:
    send = (
        message_or_cq.answer
        if isinstance(message_or_cq, Message)
        else message_or_cq.message.answer  # type: ignore[union-attr]
    )
    header = f"<b>Слово {question_num}/{total}</b>\n\n"

    if mode == "choice":
        distractors = await get_random_translations(
            word.user_id, word.id, count=3
        )
        options = [word.translation] + distractors
        random.shuffle(options)
        # Pad if not enough words in DB yet
        while len(options) < 2:
            options.append(word.translation)
        options = list(dict.fromkeys(options))  # deduplicate while preserving order

        await state.update_data(
            word_id=word.id,
            correct_translation=word.translation,
            choice_options=options,
            mode=mode,
        )
        await send(
            f"{header}Как переводится:\n\n<b>{word.word}</b>?",
            parse_mode="HTML",
            reply_markup=_choice_markup(options, word.id),
        )

    else:  # type-answer
        await state.update_data(
            word_id=word.id,
            correct_translation=word.translation,
            word_text=word.word,
            mode=mode,
        )
        await state.set_state(ReviewStates.waiting_type_answer)
        await send(
            f"{header}Переведите на русский:\n\n<b>{word.word}</b>\n\n"
            "(напишите ответ или /stop_review)",
            parse_mode="HTML",
            reply_markup=_stop_markup(),
        )


async def _advance_queue(
    message_or_cq: Message | CallbackQuery,
    state: FSMContext,
) -> None:
    """Pop the next word from the session queue and ask it, or end the session."""
    data = await state.get_data()
    queue: list[dict] = data.get("queue", [])
    session_correct: int = data.get("session_correct", 0)
    session_total: int = data.get("session_total", 0)

    if not queue:
        await state.clear()
        send = (
            message_or_cq.answer
            if isinstance(message_or_cq, Message)
            else message_or_cq.message.answer  # type: ignore[union-attr]
        )
        await send(
            f"Сессия завершена!\n\n"
            f"Правильно: {session_correct}/{session_total}\n\n"
            "Используйте /review для следующей сессии.",
            parse_mode="HTML",
            reply_markup=ReplyKeyboardRemove(),
        )
        return

    next_item = queue.pop(0)
    word_id: int = next_item["id"]
    user_id: int = next_item["user_id"]
    mode: str = next_item["mode"]
    question_num = session_total - len(queue)

    word = await get_word_by_id(word_id, user_id)
    if word is None:
        await state.update_data(queue=queue)
        await _advance_queue(message_or_cq, state)
        return

    await state.update_data(queue=queue, current_word_id=word_id, current_user_id=user_id)
    await state.set_state(ReviewStates.in_review)
    await _send_question(message_or_cq, state, word, mode, question_num, session_total)


# ── /review command ───────────────────────────────────────────────────────────


@router.message(Command("review"))
async def cmd_review(message: Message, state: FSMContext) -> None:
    user_id = message.from_user.id  # type: ignore[union-attr]
    due_words = await get_due_words(user_id, limit=20)

    if not due_words:
        await message.answer(
            "Нет слов для повторения прямо сейчас.\n\n"
            "Добавьте новые слова командой /add или возвращайтесь позже!"
        )
        return

    modes = ["choice", "type"]
    queue = []
    for i, w in enumerate(due_words):
        queue.append({"id": w.id, "user_id": w.user_id, "mode": modes[i % 2]})

    await state.set_state(ReviewStates.in_review)
    await state.update_data(
        queue=queue,
        session_total=len(queue),
        session_correct=0,
    )

    await message.answer(
        f"Начинаем повторение! {len(due_words)} слов(а) в очереди.\n\n"
        "Используйте /stop_review для выхода.",
        reply_markup=ReplyKeyboardRemove(),
    )
    await _advance_queue(message, state)


@router.message(Command("stop_review"))
async def cmd_stop_review(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    session_correct: int = data.get("session_correct", 0)
    session_total: int = data.get("session_total", 0)
    done = session_total - len(data.get("queue", []))
    await state.clear()
    await message.answer(
        f"Повторение остановлено.\n\n"
        f"Правильно: {session_correct}/{done} отвечено.",
        reply_markup=ReplyKeyboardRemove(),
    )


# ── Multiple choice answer ────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("review:choice:"))
async def handle_choice(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()

    parts = cq.data.split(":", 3)  # type: ignore[union-attr]
    if len(parts) < 4:
        return
    _, _, word_id_str, idx_str = parts
    word_id = int(word_id_str)

    data = await state.get_data()
    if data.get("current_word_id") != word_id:
        await cq.answer("Этот вопрос уже неактуален.", show_alert=False)
        return

    correct_translation: str = data["correct_translation"]
    choice_options: list[str] = data.get("choice_options", [])
    user_id: int = data["current_user_id"]

    try:
        chosen = choice_options[int(idx_str)]
    except (IndexError, ValueError):
        return

    is_correct = chosen == correct_translation

    word = await _get_word_safe(word_id, user_id)
    feedback = _build_feedback(word, is_correct, correct_translation)

    new_interval, new_ease, next_dt = process_answer(
        word.interval_days if word else 0,
        word.ease_factor if word else 2.5,
        is_correct,
    )
    await update_word_review(word_id, user_id, new_interval, new_ease, next_dt, is_correct)

    session_correct: int = data.get("session_correct", 0) + (1 if is_correct else 0)
    await state.update_data(session_correct=session_correct)

    await cq.message.answer(feedback, parse_mode="HTML")  # type: ignore[union-attr]
    await _advance_queue(cq, state)


# ── Type answer ───────────────────────────────────────────────────────────────


@router.message(ReviewStates.waiting_type_answer)
async def handle_type_answer(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text.startswith("/"):
        # Let command handlers deal with it
        return

    data = await state.get_data()
    word_id: int = data["word_id"]
    user_id: int = data.get("current_user_id", message.from_user.id)  # type: ignore[union-attr]
    correct_translation: str = data["correct_translation"]

    score = fuzz.ratio(text.lower(), correct_translation.lower())
    is_correct = score >= FUZZY_THRESHOLD

    word = await _get_word_safe(word_id, user_id)
    feedback = _build_feedback(word, is_correct, correct_translation, user_answer=text)

    new_interval, new_ease, next_dt = process_answer(
        word.interval_days if word else 0,
        word.ease_factor if word else 2.5,
        is_correct,
    )
    await update_word_review(word_id, user_id, new_interval, new_ease, next_dt, is_correct)

    session_correct: int = data.get("session_correct", 0) + (1 if is_correct else 0)
    await state.update_data(session_correct=session_correct)

    await message.answer(feedback, parse_mode="HTML")
    await state.set_state(ReviewStates.in_review)
    await _advance_queue(message, state)


# ── Stop callback ─────────────────────────────────────────────────────────────


@router.callback_query(F.data == "review:stop")
async def handle_stop(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    data = await state.get_data()
    session_correct: int = data.get("session_correct", 0)
    session_total: int = data.get("session_total", 0)
    done = session_total - len(data.get("queue", []))
    await state.clear()
    await cq.message.answer(  # type: ignore[union-attr]
        f"Повторение остановлено.\n\nПравильно: {session_correct}/{done} отвечено."
    )


# ── helpers ───────────────────────────────────────────────────────────────────


async def _get_word_safe(word_id: int, user_id: int) -> Optional[Word]:
    return await get_word_by_id(word_id, user_id)


def _build_feedback(
    word: Optional[Word],
    is_correct: bool,
    correct_translation: str,
    user_answer: Optional[str] = None,
) -> str:
    if is_correct:
        header = "Правильно!"
    else:
        header = "Неправильно."

    lines = [header, ""]
    if word:
        lines.append(f"<b>{word.word}</b> — {correct_translation}")
        if not is_correct and user_answer:
            lines.append(f"Ваш ответ: {user_answer}")
        if word.example:
            lines.append(f"<i>{word.example}</i>")
    return "\n".join(lines)
