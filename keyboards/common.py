"""Keyboard builders reused across multiple handlers."""

from __future__ import annotations

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def back_button(text: str, callback_data: str) -> InlineKeyboardMarkup:
    """Single-button keyboard with a back/cancel action."""
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=text, callback_data=callback_data)]]
    )
