"""Grammar learning handler.

Flow:
  /grammar → level menu → topic list → lesson (explanation pages) → exercises → summary
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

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

from database.models import (
    GrammarExercise,
    GrammarTopic,
    get_due_grammar_topics,
    get_exercise_by_id,
    get_grammar_progress_for_topics,
    get_grammar_topic_by_id,
    get_grammar_topics,
    get_random_grammar_exercises,
    get_user_grammar_progress,
    upsert_grammar_progress,
)
from services.srs import DEFAULT_EASE, process_answer

router = Router()

EXERCISES_PER_SESSION = 10
MASTERED_INTERVAL = 21  # days — mirrors vocabulary mastery threshold

# ── Levels available ──────────────────────────────────────────────────────────
LEVELS: list[tuple[str, bool]] = [
    ("A2", False),
    ("B1", False),
    ("B2", True),
    ("C1", False),
]


# ── FSM States ────────────────────────────────────────────────────────────────


class GrammarStates(StatesGroup):
    choosing_level = State()
    browsing_topics = State()
    reading_lesson = State()
    doing_exercises = State()


# ── Keyboard helpers ──────────────────────────────────────────────────────────


def _level_keyboard() -> InlineKeyboardMarkup:
    buttons: list[InlineKeyboardButton] = []
    for level, active in LEVELS:
        if active:
            buttons.append(
                InlineKeyboardButton(text=level, callback_data=f"grammar_level:{level}")
            )
        else:
            buttons.append(
                InlineKeyboardButton(
                    text=f"{level} (coming soon)", callback_data="grammar_noop"
                )
            )
    return InlineKeyboardMarkup(inline_keyboard=[buttons])


def _topic_status_icon(
    progress: Any,
) -> str:
    if progress is None:
        return "📖"
    now = datetime.now(timezone.utc)
    if progress.interval_days >= MASTERED_INTERVAL:
        return "✅"
    if progress.next_review_at <= now:
        return "🔁"
    return "📗"


async def _topic_list_keyboard(
    topics: list[GrammarTopic], user_id: int
) -> InlineKeyboardMarkup:
    progress_map = await get_grammar_progress_for_topics(
        user_id, [t.id for t in topics]
    )
    rows: list[list[InlineKeyboardButton]] = []
    for topic in topics:
        icon = _topic_status_icon(progress_map.get(topic.id))
        rows.append(
            [
                InlineKeyboardButton(
                    text=f"{icon} {topic.title}",
                    callback_data=f"grammar_topic:{topic.id}",
                )
            ]
        )
    rows.append(
        [InlineKeyboardButton(text="« Back to levels", callback_data="grammar_back_levels")]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def _lesson_start_keyboard(topic_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="▶ Start exercises",
                    callback_data=f"grammar_start_ex:{topic_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="« Back to topics", callback_data="grammar_back_topics"
                )
            ],
        ]
    )


def _exercise_keyboard(ex_idx: int, option_labels: list[str]) -> InlineKeyboardMarkup:
    letters = ["A", "B", "C", "D"]
    rows = [
        [
            InlineKeyboardButton(
                text=f"{letters[i]}. {opt}",
                callback_data=f"grammar_ans:{ex_idx}:{i}",
            )
        ]
        for i, opt in enumerate(option_labels)
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def _next_keyboard(ex_idx: int, total: int) -> InlineKeyboardMarkup:
    label = "Next →" if ex_idx + 1 < total else "See results →"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=label,
                    callback_data=f"grammar_next:{ex_idx + 1}",
                )
            ]
        ]
    )


# ── Lesson text helpers ───────────────────────────────────────────────────────


def _format_lesson(topic: GrammarTopic) -> list[str]:
    """Return a list of up to 3 message texts for the lesson."""
    expl = topic.explanation
    pages: list[str] = []

    # Page 1: Title + Rule
    p1 = f"<b>📚 {topic.title}</b>\n\n"
    p1 += f"<b>Rule</b>\n{expl.get('rule', '')}"
    pages.append(p1)

    # Page 2: When to use + Common mistakes
    p2 = f"<b>When to use</b>\n{expl.get('when_to_use', '')}\n\n"
    p2 += f"<b>Common mistakes</b>\n{expl.get('common_mistakes', '')}"
    pages.append(p2)

    # Page 3: Examples
    examples: list[str] = expl.get("examples", [])
    if examples:
        p3 = "<b>Examples</b>\n\n"
        p3 += "\n".join(f"• {e}" for e in examples)
        pages.append(p3)

    return pages


# ── Entry point ───────────────────────────────────────────────────────────────


@router.message(Command("grammar"))
async def cmd_grammar(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(GrammarStates.choosing_level)
    await message.answer(
        "<b>📖 Learn Grammar</b>\n\n"
        "Grammar topics are organised by CEFR level.\n"
        "Choose a level to get started:",
        reply_markup=_level_keyboard(),
    )


# ── Level selection ───────────────────────────────────────────────────────────


@router.callback_query(F.data == "grammar_noop")
async def cb_noop(callback: CallbackQuery) -> None:
    await callback.answer("This level is coming soon!", show_alert=False)


@router.callback_query(F.data.startswith("grammar_level:"))
async def cb_level_selected(callback: CallbackQuery, state: FSMContext) -> None:
    level = callback.data.split(":")[1]
    user_id = callback.from_user.id  # type: ignore[union-attr]

    topics = await get_grammar_topics(level)
    if not topics:
        await callback.answer("No topics available yet.", show_alert=True)
        return

    await state.update_data(level=level)
    await state.set_state(GrammarStates.browsing_topics)

    due = await get_due_grammar_topics(user_id, level)
    due_count = len(due)
    header = (
        f"<b>📖 {level} Grammar Topics</b>\n\n"
        f"{due_count} topic(s) due for review.\n\n"
        "Legend: 📖 New  📗 Scheduled  🔁 Due  ✅ Mastered"
    )
    keyboard = await _topic_list_keyboard(topics, user_id)
    await callback.message.edit_text(header, reply_markup=keyboard)  # type: ignore[union-attr]
    await callback.answer()


@router.callback_query(F.data == "grammar_back_levels")
async def cb_back_levels(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(GrammarStates.choosing_level)
    await callback.message.edit_text(  # type: ignore[union-attr]
        "<b>📖 Learn Grammar</b>\n\nChoose a level to get started:",
        reply_markup=_level_keyboard(),
    )
    await callback.answer()


# ── Topic selection → Lesson ──────────────────────────────────────────────────


@router.callback_query(F.data.startswith("grammar_topic:"))
async def cb_topic_selected(callback: CallbackQuery, state: FSMContext) -> None:
    topic_id = int(callback.data.split(":")[1])
    topic = await get_grammar_topic_by_id(topic_id)
    if not topic:
        await callback.answer("Topic not found.", show_alert=True)
        return

    await state.update_data(topic_id=topic_id)
    await state.set_state(GrammarStates.reading_lesson)

    pages = _format_lesson(topic)
    # Send page 1 in-place, additional pages as new messages
    await callback.message.edit_text(pages[0])  # type: ignore[union-attr]
    await callback.answer()

    msg = callback.message
    for page in pages[1:]:
        msg = await msg.answer(page)  # type: ignore[union-attr]

    await msg.answer(  # type: ignore[union-attr]
        "Ready to practise? Choose 10 exercises from the full pool.",
        reply_markup=_lesson_start_keyboard(topic_id),
    )


@router.callback_query(F.data == "grammar_back_topics")
async def cb_back_topics(callback: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    level = data.get("level", "B2")
    user_id = callback.from_user.id  # type: ignore[union-attr]

    topics = await get_grammar_topics(level)
    due = await get_due_grammar_topics(user_id, level)
    header = (
        f"<b>📖 {level} Grammar Topics</b>\n\n"
        f"{len(due)} topic(s) due for review.\n\n"
        "Legend: 📖 New  📗 Scheduled  🔁 Due  ✅ Mastered"
    )
    keyboard = await _topic_list_keyboard(topics, user_id)
    await state.set_state(GrammarStates.browsing_topics)
    # Remove the stale keyboard from the button message before posting the topic list
    await callback.message.edit_reply_markup(reply_markup=None)  # type: ignore[union-attr]
    await callback.message.answer(header, reply_markup=keyboard)  # type: ignore[union-attr]
    await callback.answer()


# ── Exercise session ──────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("grammar_start_ex:"))
async def cb_start_exercises(callback: CallbackQuery, state: FSMContext) -> None:
    topic_id = int(callback.data.split(":")[1])
    exercises = await get_random_grammar_exercises(topic_id, EXERCISES_PER_SESSION)

    if not exercises:
        await callback.answer("No exercises available for this topic.", show_alert=True)
        return

    # Serialise to IDs for storage (we re-fetch each exercise as needed)
    ex_ids = [ex.id for ex in exercises]
    await state.update_data(
        topic_id=topic_id,
        ex_ids=ex_ids,
        ex_total=len(ex_ids),
        correct=0,
        incorrect=0,
    )
    await state.set_state(GrammarStates.doing_exercises)

    await callback.message.answer(  # type: ignore[union-attr]
        f"<b>Let's go! {len(ex_ids)} exercises.</b> Good luck! 🎯"
    )
    await callback.answer()
    await _send_exercise(callback.message, state, 0)  # type: ignore[union-attr]


async def _send_exercise(message: Message, state: FSMContext, idx: int) -> None:
    data = await state.get_data()
    ex_ids: list[int] = data["ex_ids"]
    total: int = data["ex_total"]

    if idx >= total:
        await _finish_session(message, state)
        return

    ex = await get_exercise_by_id(ex_ids[idx])
    if not ex:
        await _finish_session(message, state)
        return

    question_text = f"<b>Exercise {idx + 1}/{total}</b>\n\n{ex.question}"
    await message.answer(question_text, reply_markup=_exercise_keyboard(idx, ex.options))


@router.callback_query(F.data.startswith("grammar_ans:"))
async def cb_answer(callback: CallbackQuery, state: FSMContext) -> None:
    current_state = await state.get_state()
    if current_state != GrammarStates.doing_exercises.state:
        await callback.answer()
        return

    parts = callback.data.split(":")
    ex_idx = int(parts[1])
    chosen_idx = int(parts[2])

    data = await state.get_data()
    ex_ids: list[int] = data["ex_ids"]
    total: int = data["ex_total"]

    ex = await get_exercise_by_id(ex_ids[ex_idx])
    if not ex:
        await callback.answer("Exercise not found.", show_alert=True)
        return

    correct = chosen_idx == ex.correct_idx
    letters = ["A", "B", "C", "D"]

    if correct:
        feedback = (
            f"✅ <b>Correct!</b>\n\n"
            f"<b>Hint:</b> {ex.hint}"
        )
        await state.update_data(correct=data.get("correct", 0) + 1)
    else:
        correct_letter = letters[ex.correct_idx]
        correct_text = ex.options[ex.correct_idx]
        feedback = (
            f"❌ <b>Incorrect.</b>\n\n"
            f"The correct answer was <b>{correct_letter}. {correct_text}</b>\n\n"
            f"<b>Hint:</b> {ex.hint}"
        )
        await state.update_data(incorrect=data.get("incorrect", 0) + 1)

    await callback.message.edit_reply_markup(reply_markup=None)  # type: ignore[union-attr]
    await callback.message.answer(feedback, reply_markup=_next_keyboard(ex_idx, total))  # type: ignore[union-attr]
    await callback.answer()


@router.callback_query(F.data.startswith("grammar_next:"))
async def cb_next_exercise(callback: CallbackQuery, state: FSMContext) -> None:
    next_idx = int(callback.data.split(":")[1])
    await callback.message.edit_reply_markup(reply_markup=None)  # type: ignore[union-attr]
    await callback.answer()
    await _send_exercise(callback.message, state, next_idx)  # type: ignore[union-attr]


# ── Session finish & SRS update ───────────────────────────────────────────────


async def _finish_session(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    topic_id: int = data["topic_id"]
    total: int = data["ex_total"]
    correct: int = data.get("correct", 0)
    incorrect: int = data.get("incorrect", 0)
    user_id = message.chat.id

    # Calculate SM-2 quality based on score percentage
    score_pct = correct / total if total else 0
    if score_pct >= 0.9:
        quality = 5
    elif score_pct >= 0.75:
        quality = 4
    elif score_pct >= 0.6:
        quality = 3
    else:
        quality = 1

    progress = await get_user_grammar_progress(user_id, topic_id)
    interval = progress.interval_days if progress else 0
    ease = progress.ease_factor if progress else DEFAULT_EASE

    new_interval, new_ease, next_review = process_answer(
        interval, ease, correct=score_pct >= 0.6, quality=quality
    )

    await upsert_grammar_progress(
        user_id=user_id,
        topic_id=topic_id,
        interval_days=new_interval,
        ease_factor=new_ease,
        next_review_at=next_review,
        correct=correct,
        incorrect=incorrect,
    )

    # Build summary
    stars = "⭐" * correct + "☆" * incorrect
    mastered = new_interval >= MASTERED_INTERVAL

    summary = (
        f"<b>Session complete! 🎉</b>\n\n"
        f"Score: <b>{correct}/{total}</b>  {stars}\n"
        f"Next review: <b>in {new_interval} day(s)</b>\n"
    )
    if mastered:
        summary += "\n✅ <b>Topic mastered!</b> Great work."
    elif score_pct < 0.6:
        summary += "\nKeep practising — you'll get there! 💪"

    # Offer to go back to topic list — reuse already-fetched 'data' dict
    level = data.get("level", "B2")
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📋 Back to topic list",
                    callback_data=f"grammar_level:{level}",
                )
            ]
        ]
    )
    await state.set_state(GrammarStates.browsing_topics)
    await message.answer(summary, reply_markup=keyboard)
