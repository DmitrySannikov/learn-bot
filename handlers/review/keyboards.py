from __future__ import annotations

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def stop_markup() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Stop", callback_data="review:stop")]]
    )


def choice_markup(options: list[str], word_id: int) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=opt, callback_data=f"review:choice:{word_id}:{i}")]
        for i, opt in enumerate(options)
    ]
    buttons.append([InlineKeyboardButton(text="Stop", callback_data="review:stop")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def quality_markup(word_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Easy ✓", callback_data=f"review:quality:{word_id}:5"),
                InlineKeyboardButton(text="Hard ~", callback_data=f"review:quality:{word_id}:3"),
                InlineKeyboardButton(text="Wrong ✗", callback_data=f"review:quality:{word_id}:1"),
            ]
        ]
    )
