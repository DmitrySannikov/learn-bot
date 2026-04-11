"""Review handler: spaced-repetition quiz with three modes.

- choice:  Show English word, pick the correct Russian translation from 4 options.
- type:    Show English word, user types the Russian translation (fuzzy match).
- reverse: Show Russian translation, pick the correct English word from 4 options.

Modes cycle: choice → type → reverse → choice…

After a typed answer the user rates their recall with Easy / Hard / Wrong
which maps to SM-2 quality grades 5 / 3 / 1 respectively.
Multiple-choice correct = quality 4, wrong = quality 1.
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
    get_random_words,
    get_word_by_id,
    update_streak,
    update_word_review,
)
from services.srs import process_answer

router = Router()

FUZZY_THRESHOLD = 75


class ReviewStates(StatesGroup):
    in_review = State()
    waiting_type_answer = State()
    waiting_quality = State()


# ── helpers ───────────────────────────────────────────────────────────────────


def _stop_markup() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Stop", callback_data="review:stop")]]
    )


def _choice_markup(options: list[str], word_id: int) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=opt, callback_data=f"review:choice:{word_id}:{i}")]
        for i, opt in enumerate(options)
    ]
    buttons.append([InlineKeyboardButton(text="Stop", callback_data="review:stop")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def _quality_markup(word_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Easy ✓", callback_data=f"review:quality:{word_id}:5"),
                InlineKeyboardButton(text="Hard ~", callback_data=f"review:quality:{word_id}:3"),
                InlineKeyboardButton(text="Wrong ✗", callback_data=f"review:quality:{word_id}:1"),
            ]
        ]
    )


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
    header = f"<b>Word {question_num}/{total}</b>\n\n"

    if mode == "choice":
        distractors = await get_random_translations(word.user_id, word.id, count=3)
        options = [word.translation] + distractors
        random.shuffle(options)
        while len(options) < 2:
            options.append(word.translation)
        options = list(dict.fromkeys(options))

        await state.update_data(
            word_id=word.id,
            correct_translation=word.translation,
            choice_options=options,
            mode=mode,
        )
        await send(
            f"{header}Translate to Russian:\n\n<b>{word.word}</b>",
            parse_mode="HTML",
            reply_markup=_choice_markup(options, word.id),
        )

    elif mode == "reverse":
        distractors = await get_random_words(word.user_id, word.id, count=3)
        options = [word.word] + distractors
        random.shuffle(options)
        while len(options) < 2:
            options.append(word.word)
        options = list(dict.fromkeys(options))

        await state.update_data(
            word_id=word.id,
            correct_word=word.word,
            correct_translation=word.translation,
            choice_options=options,
            mode=mode,
        )
        await send(
            f"{header}What is the English word for:\n\n<b>{word.translation}</b>",
            parse_mode="HTML",
            reply_markup=_choice_markup(options, word.id),
        )

    else:  # type
        await state.update_data(
            word_id=word.id,
            correct_translation=word.translation,
            word_text=word.word,
            mode=mode,
        )
        await state.set_state(ReviewStates.waiting_type_answer)
        await send(
            f"{header}Translate to Russian:\n\n<b>{word.word}</b>\n\n"
            "(type your answer or /stop_review)",
            parse_mode="HTML",
            reply_markup=_stop_markup(),
        )


async def _advance_queue(
    message_or_cq: Message | CallbackQuery,
    state: FSMContext,
) -> None:
    data = await state.get_data()
    queue: list[dict] = data.get("queue", [])
    session_correct: int = data.get("session_correct", 0)
    session_total: int = data.get("session_total", 0)
    user_id: int = data.get("session_user_id", 0)

    # Iterate (not recurse) to skip any words that were deleted mid-session.
    word: Optional[Word] = None
    next_item: dict = {}
    while queue:
        next_item = queue.pop(0)
        word = await get_word_by_id(next_item["id"], next_item["user_id"])
        if word is not None:
            break
    else:
        word = None  # queue exhausted without finding a live word

    send = (
        message_or_cq.answer
        if isinstance(message_or_cq, Message)
        else message_or_cq.message.answer  # type: ignore[union-attr]
    )

    if word is None:
        await state.clear()

        new_streak = 0
        if user_id:
            try:
                new_streak = await update_streak(user_id)
            except Exception:
                pass

        streak_line = f"\n🔥 Streak: <b>{new_streak} day{'s' if new_streak != 1 else ''}</b>" if new_streak else ""
        await send(
            f"Session complete!\n\n"
            f"Correct: <b>{session_correct}/{session_total}</b>"
            f"{streak_line}\n\n"
            "Use /review to start the next session.",
            parse_mode="HTML",
            reply_markup=ReplyKeyboardRemove(),
        )
        return

    word_id: int = next_item["id"]
    word_user_id: int = next_item["user_id"]
    mode: str = next_item["mode"]
    question_num = session_total - len(queue)

    await state.update_data(queue=queue, current_word_id=word_id, current_user_id=word_user_id)
    await state.set_state(ReviewStates.in_review)
    await _send_question(message_or_cq, state, word, mode, question_num, session_total)


# ── /review command ────────────────────────────────────────────────────────────


@router.message(Command("review"))
async def cmd_review(message: Message, state: FSMContext) -> None:
    user_id = message.from_user.id  # type: ignore[union-attr]

    # Support optional tag filter: /review business
    parts = (message.text or "").split(maxsplit=1)
    tag_filter = parts[1].strip() if len(parts) > 1 else None

    due_words = await get_due_words(user_id, limit=20, tag=tag_filter)

    if not due_words:
        msg = "No words due for review right now."
        if tag_filter:
            msg += f"\n\nNo words with tag <b>{tag_filter}</b> are due, or that tag doesn't exist."
        msg += "\n\nAdd new words with /add or come back later!"
        await message.answer(msg, parse_mode="HTML")
        return

    modes = ["choice", "type", "reverse"]
    queue = [
        {"id": w.id, "user_id": w.user_id, "mode": modes[i % 3]}
        for i, w in enumerate(due_words)
    ]

    await state.set_state(ReviewStates.in_review)
    await state.update_data(
        queue=queue,
        session_total=len(queue),
        session_correct=0,
        session_user_id=user_id,
    )

    tag_note = f" (tag: <b>{tag_filter}</b>)" if tag_filter else ""
    await message.answer(
        f"Starting review! <b>{len(due_words)}</b> word{'s' if len(due_words) != 1 else ''} in queue{tag_note}.\n\n"
        "Use /stop_review to exit.",
        parse_mode="HTML",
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
        f"Review stopped.\n\nCorrect: {session_correct}/{done} answered.",
        reply_markup=ReplyKeyboardRemove(),
    )


# ── Multiple choice answer ─────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("review:choice:"))
async def handle_choice(cq: CallbackQuery, state: FSMContext) -> None:
    parts = cq.data.split(":", 3)  # type: ignore[union-attr]
    if len(parts) < 4:
        await cq.answer()
        return
    _, _, word_id_str, idx_str = parts
    word_id = int(word_id_str)

    data = await state.get_data()
    if data.get("current_word_id") != word_id:
        await cq.answer("This question is no longer active.", show_alert=True)
        return

    await cq.answer()

    mode: str = data.get("mode", "choice")
    user_id: int = data["current_user_id"]
    choice_options: list[str] = data.get("choice_options", [])

    try:
        chosen = choice_options[int(idx_str)]
    except (IndexError, ValueError):
        return

    if mode == "reverse":
        correct_answer = data["correct_word"]
    else:
        correct_answer = data["correct_translation"]

    is_correct = chosen == correct_answer
    quality = 4 if is_correct else 1

    word = await get_word_by_id(word_id, user_id)
    feedback = _build_feedback(word, is_correct, data.get("correct_translation", ""))

    new_interval, new_ease, next_dt = process_answer(
        word.interval_days if word else 0,
        word.ease_factor if word else 2.5,
        is_correct,
        quality=quality,
    )
    await update_word_review(word_id, user_id, new_interval, new_ease, next_dt, is_correct)

    session_correct: int = data.get("session_correct", 0) + (1 if is_correct else 0)
    await state.update_data(session_correct=session_correct)

    await cq.message.answer(feedback, parse_mode="HTML")  # type: ignore[union-attr]
    await _advance_queue(cq, state)


# ── Type answer ────────────────────────────────────────────────────────────────


@router.message(ReviewStates.waiting_type_answer)
async def handle_type_answer(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    if text.startswith("/"):
        return

    data = await state.get_data()
    word_id: int = data["word_id"]
    user_id: int = data.get("current_user_id", message.from_user.id)  # type: ignore[union-attr]
    correct_translation: str = data["correct_translation"]

    score = fuzz.ratio(text.lower(), correct_translation.lower())
    is_correct = score >= FUZZY_THRESHOLD

    word = await get_word_by_id(word_id, user_id)
    feedback = _build_feedback(word, is_correct, correct_translation, user_answer=text)

    await state.update_data(
        pending_word_id=word_id,
        pending_user_id=user_id,
        pending_is_correct=is_correct,
        pending_interval=word.interval_days if word else 0,
        pending_ease=word.ease_factor if word else 2.5,
    )
    await state.set_state(ReviewStates.waiting_quality)

    await message.answer(
        feedback + "\n\nHow well did you recall it?",
        parse_mode="HTML",
        reply_markup=_quality_markup(word_id),
    )


# ── Quality rating after typed answer ─────────────────────────────────────────


@router.callback_query(F.data.startswith("review:quality:"))
async def handle_quality(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()

    parts = cq.data.split(":")  # review:quality:<word_id>:<quality>
    if len(parts) < 4:
        return
    quality = int(parts[3])

    data = await state.get_data()
    word_id: int = data.get("pending_word_id", data.get("word_id", 0))
    user_id: int = data.get("pending_user_id", data.get("current_user_id", 0))
    is_correct: bool = data.get("pending_is_correct", quality >= 3)
    interval: int = data.get("pending_interval", 0)
    ease: float = data.get("pending_ease", 2.5)

    new_interval, new_ease, next_dt = process_answer(interval, ease, is_correct, quality=quality)
    await update_word_review(word_id, user_id, new_interval, new_ease, next_dt, is_correct)

    session_correct: int = data.get("session_correct", 0) + (1 if is_correct else 0)
    await state.update_data(
        session_correct=session_correct,
        current_word_id=word_id,
        current_user_id=user_id,
    )

    await state.set_state(ReviewStates.in_review)
    await _advance_queue(cq, state)


# ── Stop callback ──────────────────────────────────────────────────────────────


@router.callback_query(F.data == "review:stop")
async def handle_stop(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    data = await state.get_data()
    session_correct: int = data.get("session_correct", 0)
    session_total: int = data.get("session_total", 0)
    done = session_total - len(data.get("queue", []))
    await state.clear()
    await cq.message.answer(  # type: ignore[union-attr]
        f"Review stopped.\n\nCorrect: {session_correct}/{done} answered."
    )


# ── helpers ────────────────────────────────────────────────────────────────────


def _build_feedback(
    word: Optional[Word],
    is_correct: bool,
    correct_translation: str,
    user_answer: Optional[str] = None,
) -> str:
    header = "Correct!" if is_correct else "Incorrect."
    lines = [f"<b>{header}</b>", ""]

    if word:
        lines.append(f"<b>{word.word}</b> — {correct_translation}")
        if not is_correct and user_answer:
            lines.append(f"Your answer: {user_answer}")
        if word.example:
            lines.append(f"<i>{word.example}</i>")
    return "\n".join(lines)
