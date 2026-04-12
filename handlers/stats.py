from __future__ import annotations

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

from database.models import get_stats, get_user, update_user_goal, upsert_user

router = Router()


class GoalStates(StatesGroup):
    waiting_for_goal = State()


@router.message(Command("stats"))
async def cmd_stats(message: Message) -> None:
    user_id = message.from_user.id  # type: ignore[union-attr]
    await upsert_user(user_id)
    s = await get_stats(user_id)
    user = await get_user(user_id)

    total: int = s["total"]
    due: int = s["due"]
    mastered: int = s["mastered"]
    correct: int = s["correct"]
    incorrect: int = s["incorrect"]
    answered = correct + incorrect
    accuracy = round(correct / answered * 100) if answered else 0
    learning = total - mastered

    streak = user.streak if user else 0
    daily_goal = user.daily_goal if user else 10

    lines = [
        "<b>Your statistics</b>",
        "",
        f"Total words:      <b>{total}</b>",
        f"Mastered (≥21d):  <b>{mastered}</b>",
        f"In progress:      <b>{learning}</b>",
        f"Due for review:   <b>{due}</b>",
        "",
        f"Total answers:    <b>{answered}</b>",
        f"Correct:          <b>{correct}</b>",
        f"Incorrect:        <b>{incorrect}</b>",
        f"Accuracy:         <b>{accuracy}%</b>",
        "",
        f"🔥 Streak:        <b>{streak} day{'s' if streak != 1 else ''}</b>",
        f"🎯 Daily goal:    <b>{daily_goal} words</b>",
    ]

    if due > 0:
        lines += [
            "",
            f"You have <b>{due}</b> word{'s' if due != 1 else ''} ready for review. /review",
        ]
    elif total == 0:
        lines += ["", "Add your first word with /add!"]
    else:
        lines += ["", "Great work, everything reviewed for today!"]

    markup = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Set daily goal", callback_data="stats:set_goal")]
        ]
    )
    await message.answer("\n".join(lines), parse_mode="HTML", reply_markup=markup)


@router.callback_query(lambda cq: cq.data == "stats:set_goal")
async def prompt_goal(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    await state.set_state(GoalStates.waiting_for_goal)
    await cq.message.answer(  # type: ignore[union-attr]
        "Enter your daily review goal (number of words, e.g. 10):"
    )


@router.message(GoalStates.waiting_for_goal)
async def process_goal(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()
    if not text.isdigit() or int(text) < 1:
        await message.answer("Please enter a positive number.")
        return
    goal = int(text)
    user_id = message.from_user.id  # type: ignore[union-attr]
    await update_user_goal(user_id, goal)
    await state.clear()
    await message.answer(f"Daily goal set to <b>{goal}</b> words.", parse_mode="HTML")
