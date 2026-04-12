from __future__ import annotations

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

SKIP_LABEL = "Skip"
CANCEL_LABEL = "Cancel"


def cancel_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=CANCEL_LABEL)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def skip_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=SKIP_LABEL)], [KeyboardButton(text=CANCEL_LABEL)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def suggestion_markup(translation: str, example: str | None) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = [
        [InlineKeyboardButton(text=f'Use "{translation}"', callback_data="suggest:use")],
        [InlineKeyboardButton(text="Enter my own translation", callback_data="suggest:own")],
    ]
    if example:
        rows.insert(
            1,
            [
                InlineKeyboardButton(
                    text=f'Also use example: "{example[:40]}{"…" if len(example) > 40 else ""}"',
                    callback_data="suggest:use_example",
                )
            ],
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)
