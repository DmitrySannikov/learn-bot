from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from database.models import GrammarTopic, get_grammar_progress_for_topics

MASTERED_INTERVAL = 21  # days — mirrors vocabulary mastery threshold

LEVELS: list[tuple[str, bool]] = [
    ("A2", False),
    ("B1", False),
    ("B2", True),
    ("C1", False),
]


def level_keyboard() -> InlineKeyboardMarkup:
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


def topic_status_icon(progress: Any) -> str:
    if progress is None:
        return "📖"
    now = datetime.now(timezone.utc)
    if progress.interval_days >= MASTERED_INTERVAL:
        return "✅"
    if progress.next_review_at <= now:
        return "🔁"
    return "📗"


async def topic_list_keyboard(
    topics: list[GrammarTopic], user_id: int
) -> InlineKeyboardMarkup:
    progress_map = await get_grammar_progress_for_topics(
        user_id, [t.id for t in topics]
    )
    rows: list[list[InlineKeyboardButton]] = []
    for topic in topics:
        icon = topic_status_icon(progress_map.get(topic.id))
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


def lesson_start_keyboard(topic_id: int) -> InlineKeyboardMarkup:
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


def exercise_keyboard(ex_idx: int, option_labels: list[str]) -> InlineKeyboardMarkup:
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


def next_keyboard(ex_idx: int, total: int) -> InlineKeyboardMarkup:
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


def back_to_topic_list_keyboard(level: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📋 Back to topic list",
                    callback_data=f"grammar_level:{level}",
                )
            ]
        ]
    )
