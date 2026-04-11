"""Reminder settings handler.

/reminders — shows current reminder state with toggle and time-setting controls.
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

from database.models import get_user, update_user_reminder, upsert_user

router = Router()


class ReminderStates(StatesGroup):
    waiting_for_time = State()


def _reminder_markup(enabled: bool, reminder_time: str) -> InlineKeyboardMarkup:
    toggle_text = "🔕 Disable reminders" if enabled else "🔔 Enable reminders"
    toggle_cb = "reminder:disable" if enabled else "reminder:enable"

    rows: list[list[InlineKeyboardButton]] = [
        [InlineKeyboardButton(text=toggle_text, callback_data=toggle_cb)],
    ]
    if enabled:
        rows.append([
            InlineKeyboardButton(
                text=f"⏰ Change time (currently {reminder_time} UTC)",
                callback_data="reminder:set_time",
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


async def _show_reminder_settings(target: Message | CallbackQuery, user_id: int) -> None:
    user = await get_user(user_id)
    enabled = user.reminder_enabled if user else False
    reminder_time = user.reminder_time if user else "09:00"

    status = f"🔔 <b>ON</b> — reminds you daily at <b>{reminder_time} UTC</b>" if enabled else "🔕 <b>OFF</b>"
    text = f"<b>Daily reminders</b>\n\nStatus: {status}"

    markup = _reminder_markup(enabled, reminder_time)

    if isinstance(target, Message):
        await target.answer(text, parse_mode="HTML", reply_markup=markup)
    else:
        await target.message.edit_text(text, parse_mode="HTML", reply_markup=markup)  # type: ignore[union-attr]


@router.message(Command("reminders"))
async def cmd_reminders(message: Message) -> None:
    user_id = message.from_user.id  # type: ignore[union-attr]
    await upsert_user(user_id)
    await _show_reminder_settings(message, user_id)


@router.callback_query(F.data == "reminder:enable")
async def handle_enable(cq: CallbackQuery) -> None:
    await cq.answer("Reminders enabled.")
    user_id = cq.from_user.id
    user = await get_user(user_id)
    reminder_time = user.reminder_time if user else "09:00"
    await update_user_reminder(user_id, enabled=True, reminder_time=reminder_time)
    await _show_reminder_settings(cq, user_id)


@router.callback_query(F.data == "reminder:disable")
async def handle_disable(cq: CallbackQuery) -> None:
    await cq.answer("Reminders disabled.")
    user_id = cq.from_user.id
    user = await get_user(user_id)
    reminder_time = user.reminder_time if user else "09:00"
    await update_user_reminder(user_id, enabled=False, reminder_time=reminder_time)
    await _show_reminder_settings(cq, user_id)


@router.callback_query(F.data == "reminder:set_time")
async def handle_set_time(cq: CallbackQuery, state: FSMContext) -> None:
    await cq.answer()
    await state.set_state(ReminderStates.waiting_for_time)
    await cq.message.answer(  # type: ignore[union-attr]
        "Enter the reminder time in <b>HH:MM</b> format (UTC), e.g. <code>09:00</code>:",
        parse_mode="HTML",
    )


@router.message(ReminderStates.waiting_for_time)
async def process_time(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()

    # Validate HH:MM format
    parts = text.split(":")
    valid = (
        len(parts) == 2
        and parts[0].isdigit()
        and parts[1].isdigit()
        and 0 <= int(parts[0]) <= 23
        and 0 <= int(parts[1]) <= 59
    )
    if not valid:
        await message.answer("Invalid format. Please use HH:MM, e.g. <code>09:00</code>.", parse_mode="HTML")
        return

    reminder_time = f"{int(parts[0]):02d}:{int(parts[1]):02d}"
    user_id = message.from_user.id  # type: ignore[union-attr]
    await update_user_reminder(user_id, enabled=True, reminder_time=reminder_time)
    await state.clear()
    await message.answer(
        f"Reminder time set to <b>{reminder_time} UTC</b>. Reminders are now enabled.",
        parse_mode="HTML",
    )
