"""Grammar learning handler.

Flow:
  /grammar → level menu → topic list → lesson (explanation pages) → exercises → summary
"""

from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    Message,
)

from database.models import (
    GrammarTopic,
    get_due_grammar_topics,
    get_exercise_by_id,
    get_grammar_topic_by_id,
    get_grammar_topics,
    get_random_grammar_exercises,
    get_user_grammar_progress,
    upsert_grammar_progress,
)
from handlers.grammar.keyboards import (
    back_to_topic_list_keyboard,
    exercise_keyboard,
    lesson_start_keyboard,
    level_keyboard,
    next_keyboard,
    topic_list_keyboard,
)
from handlers.grammar.states import GrammarStates
from services.srs import DEFAULT_EASE, process_answer

router = Router()

EXERCISES_PER_SESSION = 10
MASTERED_INTERVAL = 21  # days — mirrors vocabulary mastery threshold


# ── Lesson text helper ────────────────────────────────────────────────────────


def _format_lesson(topic: GrammarTopic) -> list[str]:
    """Return a list of up to 3 message texts for the lesson."""
    expl = topic.explanation
    pages: list[str] = []

    p1 = f"<b>📚 {topic.title}</b>\n\n"
    p1 += f"<b>Rule</b>\n{expl.get('rule', '')}"
    pages.append(p1)

    p2 = f"<b>When to use</b>\n{expl.get('when_to_use', '')}\n\n"
    p2 += f"<b>Common mistakes</b>\n{expl.get('common_mistakes', '')}"
    pages.append(p2)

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
        reply_markup=level_keyboard(),
    )


# ── Level selection ───────────────────────────────────────────────────────────


@router.callback_query(F.data == "grammar_noop")
async def cb_noop(callback: CallbackQuery) -> None:
    await callback.answer("This level is coming soon!", show_alert=False)


@router.callback_query(F.data.startswith("grammar_level:"))
async def cb_level_selected(callback: CallbackQuery, state: FSMContext) -> None:
    level = callback.data.split(":")[1] if callback.data else ""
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
    keyboard = await topic_list_keyboard(topics, user_id)
    await callback.message.edit_text(header, reply_markup=keyboard)  # type: ignore[union-attr]
    await callback.answer()


@router.callback_query(F.data == "grammar_back_levels")
async def cb_back_levels(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(GrammarStates.choosing_level)
    await callback.message.edit_text(  # type: ignore[union-attr]
        "<b>📖 Learn Grammar</b>\n\nChoose a level to get started:",
        reply_markup=level_keyboard(),
    )
    await callback.answer()


# ── Topic selection → Lesson ──────────────────────────────────────────────────


@router.callback_query(F.data.startswith("grammar_topic:"))
async def cb_topic_selected(callback: CallbackQuery, state: FSMContext) -> None:
    topic_id = int(callback.data.split(":")[1]) if callback.data else 0
    topic = await get_grammar_topic_by_id(topic_id)
    if not topic:
        await callback.answer("Topic not found.", show_alert=True)
        return

    await state.update_data(topic_id=topic_id)
    await state.set_state(GrammarStates.reading_lesson)

    pages = _format_lesson(topic)
    await callback.message.edit_text(pages[0])  # type: ignore[union-attr]
    await callback.answer()

    msg = callback.message
    for page in pages[1:]:
        msg = await msg.answer(page)  # type: ignore[union-attr]

    await msg.answer(  # type: ignore[union-attr]
        "Ready to practise? Choose 10 exercises from the full pool.",
        reply_markup=lesson_start_keyboard(topic_id),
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
    keyboard = await topic_list_keyboard(topics, user_id)
    await state.set_state(GrammarStates.browsing_topics)
    await callback.message.edit_reply_markup(reply_markup=None)  # type: ignore[union-attr]
    await callback.message.answer(header, reply_markup=keyboard)  # type: ignore[union-attr]
    await callback.answer()


# ── Exercise session ──────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("grammar_start_ex:"))
async def cb_start_exercises(callback: CallbackQuery, state: FSMContext) -> None:
    topic_id = int(callback.data.split(":")[1]) if callback.data else 0
    exercises = await get_random_grammar_exercises(topic_id, EXERCISES_PER_SESSION)

    if not exercises:
        await callback.answer("No exercises available for this topic.", show_alert=True)
        return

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
    await message.answer(question_text, reply_markup=exercise_keyboard(idx, ex.options))


@router.callback_query(F.data.startswith("grammar_ans:"))
async def cb_answer(callback: CallbackQuery, state: FSMContext) -> None:
    current_state = await state.get_state()
    if current_state != GrammarStates.doing_exercises.state:
        await callback.answer()
        return

    parts = callback.data.split(":") if callback.data else []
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
        feedback = f"✅ <b>Correct!</b>\n\n<b>Hint:</b> {ex.hint}"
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
    await callback.message.answer(feedback, reply_markup=next_keyboard(ex_idx, total))  # type: ignore[union-attr]
    await callback.answer()


@router.callback_query(F.data.startswith("grammar_next:"))
async def cb_next_exercise(callback: CallbackQuery, state: FSMContext) -> None:
    next_idx = (
        int(callback.data.split(":")[1])
        if callback.data and len(callback.data.split(":")) > 1
        else 0
    )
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

    level = data.get("level", "B2")
    await state.set_state(GrammarStates.browsing_topics)
    await message.answer(summary, reply_markup=back_to_topic_list_keyboard(level))
