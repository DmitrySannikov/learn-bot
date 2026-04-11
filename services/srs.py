"""Simplified SM-2 spaced repetition algorithm.

Quality scale:
    5 — perfect response
    4 — correct response after a hesitation
    3 — correct response recalled with serious difficulty
    2 — incorrect response; correct one was easy to recall
    1 — incorrect response; correct one was remembered
    0 — total blackout

For the bot we map:
    correct   → quality 4
    incorrect → quality 1
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone


DEFAULT_EASE = 2.5
MIN_EASE = 1.3


def calculate_next_review(
    interval: int,
    ease: float,
    quality: int,
) -> tuple[int, float]:
    """Return (new_interval_days, new_ease_factor)."""
    if quality < 3:
        new_interval = 1
        new_ease = max(MIN_EASE, ease - 0.2)
    else:
        if interval == 0:
            new_interval = 1
        elif interval == 1:
            new_interval = 6
        else:
            new_interval = round(interval * ease)
        new_ease = ease + 0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)
        new_ease = max(MIN_EASE, new_ease)

    return new_interval, new_ease


def next_review_datetime(interval_days: int) -> datetime:
    return datetime.now(timezone.utc) + timedelta(days=interval_days)


def process_answer(
    interval: int,
    ease: float,
    correct: bool,
) -> tuple[int, float, datetime]:
    """High-level helper: returns (new_interval, new_ease, next_review_at)."""
    quality = 4 if correct else 1
    new_interval, new_ease = calculate_next_review(interval, ease, quality)
    next_dt = next_review_datetime(new_interval)
    return new_interval, new_ease, next_dt
