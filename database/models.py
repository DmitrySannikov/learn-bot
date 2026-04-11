from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

import aiosqlite

from database.db import get_db


@dataclass
class Word:
    id: int
    user_id: int
    word: str
    translation: str
    example: Optional[str]
    interval_days: int
    ease_factor: float
    next_review_at: datetime
    correct_count: int
    incorrect_count: int
    created_at: datetime

    @staticmethod
    def _parse_dt(value: str) -> datetime:
        try:
            return datetime.fromisoformat(value).replace(tzinfo=timezone.utc)
        except ValueError:
            return datetime.now(timezone.utc)

    @classmethod
    def from_row(cls, row: aiosqlite.Row) -> "Word":
        return cls(
            id=row[0],
            user_id=row[1],
            word=row[2],
            translation=row[3],
            example=row[4],
            interval_days=row[5],
            ease_factor=row[6],
            next_review_at=cls._parse_dt(row[7]),
            correct_count=row[8],
            incorrect_count=row[9],
            created_at=cls._parse_dt(row[10]),
        )


# ── CRUD ─────────────────────────────────────────────────────────────────────


async def add_word(
    user_id: int, word: str, translation: str, example: Optional[str]
) -> int:
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        cursor = await db.execute(
            """
            INSERT INTO words (user_id, word, translation, example, next_review_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (user_id, word.strip(), translation.strip(), example, now),
        )
        await db.commit()
        return cursor.lastrowid  # type: ignore[return-value]


async def get_word_by_id(word_id: int, user_id: int) -> Optional[Word]:
    async with get_db() as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM words WHERE id = ? AND user_id = ?",
            (word_id, user_id),
        ) as cur:
            row = await cur.fetchone()
    return Word.from_row(row) if row else None


async def get_all_words(user_id: int, offset: int = 0, limit: int = 10) -> list[Word]:
    async with get_db() as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM words WHERE user_id = ? ORDER BY created_at DESC LIMIT ? OFFSET ?",
            (user_id, limit, offset),
        ) as cur:
            rows = await cur.fetchall()
    return [Word.from_row(r) for r in rows]


async def count_words(user_id: int) -> int:
    async with get_db() as db:
        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ?", (user_id,)
        ) as cur:
            row = await cur.fetchone()
    return row[0] if row else 0


async def delete_word(word_id: int, user_id: int) -> bool:
    async with get_db() as db:
        cursor = await db.execute(
            "DELETE FROM words WHERE id = ? AND user_id = ?", (word_id, user_id)
        )
        await db.commit()
    return cursor.rowcount > 0


async def get_due_words(user_id: int, limit: int = 20) -> list[Word]:
    """Return words whose next_review_at is now or in the past."""
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            """
            SELECT * FROM words
            WHERE user_id = ? AND next_review_at <= ?
            ORDER BY next_review_at ASC
            LIMIT ?
            """,
            (user_id, now, limit),
        ) as cur:
            rows = await cur.fetchall()
    return [Word.from_row(r) for r in rows]


async def get_random_translations(
    user_id: int, exclude_id: int, count: int = 3
) -> list[str]:
    """Return random translations for building multiple-choice distractors."""
    async with get_db() as db:
        async with db.execute(
            "SELECT translation FROM words WHERE user_id = ? AND id != ? ORDER BY RANDOM() LIMIT ?",
            (user_id, exclude_id, count),
        ) as cur:
            rows = await cur.fetchall()
    return [r[0] for r in rows]


async def update_word_review(
    word_id: int,
    user_id: int,
    interval_days: int,
    ease_factor: float,
    next_review_at: datetime,
    correct: bool,
) -> None:
    count_col = "correct_count" if correct else "incorrect_count"
    async with get_db() as db:
        await db.execute(
            f"""
            UPDATE words
            SET interval_days = ?, ease_factor = ?, next_review_at = ?,
                {count_col} = {count_col} + 1
            WHERE id = ? AND user_id = ?
            """,
            (interval_days, ease_factor, next_review_at.isoformat(), word_id, user_id),
        )
        await db.commit()


async def get_stats(user_id: int) -> dict:
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ?", (user_id,)
        ) as cur:
            total = (await cur.fetchone())[0]

        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ? AND next_review_at <= ?",
            (user_id, now),
        ) as cur:
            due = (await cur.fetchone())[0]

        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ? AND interval_days >= 21",
            (user_id,),
        ) as cur:
            mastered = (await cur.fetchone())[0]

        async with db.execute(
            "SELECT SUM(correct_count), SUM(incorrect_count) FROM words WHERE user_id = ?",
            (user_id,),
        ) as cur:
            row = await cur.fetchone()
            correct_total = row[0] or 0
            incorrect_total = row[1] or 0

    return {
        "total": total,
        "due": due,
        "mastered": mastered,
        "correct": correct_total,
        "incorrect": incorrect_total,
    }
