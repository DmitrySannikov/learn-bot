from __future__ import annotations

import json
import random
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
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
    tags: Optional[str] = None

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
            tags=row[11] if len(row) > 11 else None,
        )

    def tag_list(self) -> list[str]:
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]


@dataclass
class User:
    user_id: int
    streak: int
    last_review_date: Optional[str]
    daily_goal: int
    reminder_enabled: bool
    reminder_time: str
    grammar_reminder_enabled: bool = False
    grammar_reminder_time: str = "09:00"

    @classmethod
    def from_row(cls, row: aiosqlite.Row) -> "User":
        return cls(
            user_id=row[0],
            streak=row[1],
            last_review_date=row[2],
            daily_goal=row[3],
            reminder_enabled=bool(row[4]),
            reminder_time=row[5],
            grammar_reminder_enabled=bool(row[6]) if len(row) > 6 else False,
            grammar_reminder_time=row[7] if len(row) > 7 else "09:00",
        )


# Sentinel for "leave this field unchanged" in update_word.
_UNSET = object()


# ── Word CRUD ─────────────────────────────────────────────────────────────────


async def add_word(
    user_id: int,
    word: str,
    translation: str,
    example: Optional[str],
    tags: Optional[str] = None,
) -> int:
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        cursor = await db.execute(
            """
            INSERT INTO words (user_id, word, translation, example, next_review_at, tags)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, word.strip(), translation.strip(), example, now, tags),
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


async def update_word(
    word_id: int,
    user_id: int,
    word: object = _UNSET,
    translation: object = _UNSET,
    example: object = _UNSET,
    tags: object = _UNSET,
) -> bool:
    """Update one or more fields of a word.

    Pass a string value to set a field, an empty string ``""`` or ``None`` to
    clear a nullable field to NULL, or omit the argument entirely to leave it
    unchanged.  ``word`` and ``translation`` are required fields and cannot be
    cleared to NULL.
    """
    fields: list[str] = []
    values: list = []

    if word is not _UNSET:
        fields.append("word = ?")
        values.append(str(word).strip() if word else word)
    if translation is not _UNSET:
        fields.append("translation = ?")
        values.append(str(translation).strip() if translation else translation)
    if example is not _UNSET:
        fields.append("example = ?")
        values.append(example if example else None)
    if tags is not _UNSET:
        fields.append("tags = ?")
        values.append(tags if tags else None)

    if not fields:
        return False
    values.extend([word_id, user_id])
    async with get_db() as db:
        cursor = await db.execute(
            f"UPDATE words SET {', '.join(fields)} WHERE id = ? AND user_id = ?",
            values,
        )
        await db.commit()
    return cursor.rowcount > 0


async def get_due_words(user_id: int, limit: int = 20, tag: Optional[str] = None) -> list[Word]:
    """Return words whose next_review_at is now or in the past, optionally filtered by tag."""
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        db.row_factory = aiosqlite.Row
        if tag:
            async with db.execute(
                """
                SELECT * FROM words
                WHERE user_id = ? AND next_review_at <= ?
                  AND (tags = ? OR tags LIKE ? OR tags LIKE ? OR tags LIKE ?)
                ORDER BY next_review_at ASC
                LIMIT ?
                """,
                (user_id, now, tag, f"{tag},%", f"%,{tag}", f"%,{tag},%", limit),
            ) as cur:
                rows = await cur.fetchall()
        else:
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
    async with get_db() as db:
        async with db.execute(
            "SELECT translation FROM words WHERE user_id = ? AND id != ? ORDER BY RANDOM() LIMIT ?",
            (user_id, exclude_id, count),
        ) as cur:
            rows = await cur.fetchall()
    return [r[0] for r in rows]


async def get_random_words(
    user_id: int, exclude_id: int, count: int = 3
) -> list[str]:
    """Return random English words for reverse-mode distractors."""
    async with get_db() as db:
        async with db.execute(
            "SELECT word FROM words WHERE user_id = ? AND id != ? ORDER BY RANDOM() LIMIT ?",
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


async def get_all_tags(user_id: int) -> list[str]:
    """Return a deduplicated sorted list of all tags used by a user."""
    async with get_db() as db:
        async with db.execute(
            "SELECT tags FROM words WHERE user_id = ? AND tags IS NOT NULL",
            (user_id,),
        ) as cur:
            rows = await cur.fetchall()
    tag_set: set[str] = set()
    for (tags_str,) in rows:
        for t in tags_str.split(","):
            t = t.strip()
            if t:
                tag_set.add(t)
    return sorted(tag_set)


async def get_stats(user_id: int) -> dict:
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ?", (user_id,)
        ) as cur:
            row = await cur.fetchone()
            total = row[0] if row else 0

        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ? AND next_review_at <= ?",
            (user_id, now),
        ) as cur:
            row = await cur.fetchone()
            due = row[0] if row else 0

        async with db.execute(
            "SELECT COUNT(*) FROM words WHERE user_id = ? AND interval_days >= 21",
            (user_id,),
        ) as cur:
            row = await cur.fetchone()
            mastered = row[0] if row else 0

        async with db.execute(
            "SELECT SUM(correct_count), SUM(incorrect_count) FROM words WHERE user_id = ?",
            (user_id,),
        ) as cur:
            row = await cur.fetchone()
            correct_total = (row[0] or 0) if row else 0
            incorrect_total = (row[1] or 0) if row else 0

    return {
        "total": total,
        "due": due,
        "mastered": mastered,
        "correct": correct_total,
        "incorrect": incorrect_total,
    }


# ── User CRUD ─────────────────────────────────────────────────────────────────


async def upsert_user(user_id: int) -> None:
    async with get_db() as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id) VALUES (?)", (user_id,)
        )
        await db.commit()


async def get_user(user_id: int) -> Optional[User]:
    async with get_db() as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cur:
            row = await cur.fetchone()
    return User.from_row(row) if row else None


async def update_user_reminder(
    user_id: int, enabled: bool, reminder_time: str
) -> None:
    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO users (user_id, reminder_enabled, reminder_time)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                reminder_enabled = excluded.reminder_enabled,
                reminder_time    = excluded.reminder_time
            """,
            (user_id, int(enabled), reminder_time),
        )
        await db.commit()


async def update_user_grammar_reminder(
    user_id: int, enabled: bool, reminder_time: str
) -> None:
    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO users (user_id, grammar_reminder_enabled, grammar_reminder_time)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                grammar_reminder_enabled = excluded.grammar_reminder_enabled,
                grammar_reminder_time    = excluded.grammar_reminder_time
            """,
            (user_id, int(enabled), reminder_time),
        )
        await db.commit()


async def get_users_with_grammar_reminders_due(current_time_hhmm: str) -> list[int]:
    """Return user_ids whose grammar reminders are enabled and due at current_time_hhmm."""
    async with get_db() as db:
        async with db.execute(
            """
            SELECT user_id FROM users
            WHERE grammar_reminder_enabled = 1 AND grammar_reminder_time = ?
            """,
            (current_time_hhmm,),
        ) as cur:
            rows = await cur.fetchall()
    return [r[0] for r in rows]


async def count_due_grammar_topics(user_id: int) -> int:
    """Return the number of grammar topics due for review across all levels."""
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        async with db.execute(
            """
            SELECT COUNT(*) FROM grammar_topics t
            LEFT JOIN user_grammar_progress p ON t.id = p.topic_id AND p.user_id = ?
            WHERE p.topic_id IS NULL OR p.next_review_at <= ?
            """,
            (user_id, now),
        ) as cur:
            row = await cur.fetchone()
    return row[0] if row else 0


async def update_user_goal(user_id: int, daily_goal: int) -> None:
    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO users (user_id, daily_goal)
            VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET daily_goal = excluded.daily_goal
            """,
            (user_id, daily_goal),
        )
        await db.commit()


async def update_streak(user_id: int) -> int:
    """Update the streak for a user after completing a review session. Returns new streak value."""
    today = date.today().isoformat()
    user = await get_user(user_id)
    if user is None:
        await upsert_user(user_id)
        user = await get_user(user_id)

    last = user.last_review_date if user else None
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    if last == today:
        return user.streak if user else 1

    if last == yesterday:
        new_streak = (user.streak if user else 0) + 1
    else:
        new_streak = 1

    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO users (user_id, streak, last_review_date)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                streak           = excluded.streak,
                last_review_date = excluded.last_review_date
            """,
            (user_id, new_streak, today),
        )
        await db.commit()
    return new_streak


async def get_users_with_reminders_due(current_time_hhmm: str) -> list[int]:
    """Return user_ids whose reminders are enabled and whose reminder_time matches current_time_hhmm."""
    async with get_db() as db:
        async with db.execute(
            """
            SELECT user_id FROM users
            WHERE reminder_enabled = 1 AND reminder_time = ?
            """,
            (current_time_hhmm,),
        ) as cur:
            rows = await cur.fetchall()
    return [r[0] for r in rows]


# ── Grammar ────────────────────────────────────────────────────────────────────


@dataclass
class GrammarTopic:
    id: int
    level: str
    title: str
    explanation: dict  # parsed JSON: rule / when_to_use / common_mistakes / examples
    order_num: int

    @classmethod
    def from_row(cls, row: aiosqlite.Row) -> "GrammarTopic":
        return cls(
            id=row[0],
            level=row[1],
            title=row[2],
            explanation=json.loads(row[3]),
            order_num=row[4],
        )


@dataclass
class GrammarExercise:
    id: int
    topic_id: int
    question: str
    options: list[str]  # parsed JSON list
    correct_idx: int
    hint: str

    @classmethod
    def from_row(cls, row: aiosqlite.Row) -> "GrammarExercise":
        return cls(
            id=row[0],
            topic_id=row[1],
            question=row[2],
            options=json.loads(row[3]),
            correct_idx=row[4],
            hint=row[5],
        )


@dataclass
class UserGrammarProgress:
    user_id: int
    topic_id: int
    interval_days: int
    ease_factor: float
    next_review_at: datetime
    correct_count: int
    incorrect_count: int

    @staticmethod
    def _parse_dt(value: str) -> datetime:
        try:
            return datetime.fromisoformat(value).replace(tzinfo=timezone.utc)
        except ValueError:
            return datetime.now(timezone.utc)

    @classmethod
    def from_row(cls, row: aiosqlite.Row) -> "UserGrammarProgress":
        return cls(
            user_id=row[0],
            topic_id=row[1],
            interval_days=row[2],
            ease_factor=row[3],
            next_review_at=cls._parse_dt(row[4]),
            correct_count=row[5],
            incorrect_count=row[6],
        )


async def get_grammar_topics(level: str) -> list[GrammarTopic]:
    async with get_db() as db:
        async with db.execute(
            "SELECT id, level, title, explanation, order_num "
            "FROM grammar_topics WHERE level = ? ORDER BY order_num",
            (level,),
        ) as cur:
            rows = await cur.fetchall()
    return [GrammarTopic.from_row(r) for r in rows]


async def get_grammar_topic_by_id(topic_id: int) -> Optional[GrammarTopic]:
    async with get_db() as db:
        async with db.execute(
            "SELECT id, level, title, explanation, order_num "
            "FROM grammar_topics WHERE id = ?",
            (topic_id,),
        ) as cur:
            row = await cur.fetchone()
    return GrammarTopic.from_row(row) if row else None


async def get_grammar_exercises(topic_id: int) -> list[GrammarExercise]:
    async with get_db() as db:
        async with db.execute(
            "SELECT id, topic_id, question, options, correct_idx, hint "
            "FROM grammar_exercises WHERE topic_id = ?",
            (topic_id,),
        ) as cur:
            rows = await cur.fetchall()
    return [GrammarExercise.from_row(r) for r in rows]


async def get_exercise_by_id(exercise_id: int) -> Optional[GrammarExercise]:
    async with get_db() as db:
        async with db.execute(
            "SELECT id, topic_id, question, options, correct_idx, hint "
            "FROM grammar_exercises WHERE id = ?",
            (exercise_id,),
        ) as cur:
            row = await cur.fetchone()
    return GrammarExercise.from_row(row) if row else None


async def get_random_grammar_exercises(topic_id: int, n: int = 10) -> list[GrammarExercise]:
    """Return up to n randomly sampled exercises for the given topic."""
    all_exercises = await get_grammar_exercises(topic_id)
    sample_size = min(n, len(all_exercises))
    return random.sample(all_exercises, sample_size)


async def get_grammar_progress_for_topics(
    user_id: int, topic_ids: list[int]
) -> dict[int, UserGrammarProgress]:
    """Return a mapping of topic_id → progress for all given topic IDs in one query."""
    if not topic_ids:
        return {}
    placeholders = ",".join("?" * len(topic_ids))
    async with get_db() as db:
        async with db.execute(
            f"SELECT user_id, topic_id, interval_days, ease_factor, next_review_at, "
            f"correct_count, incorrect_count "
            f"FROM user_grammar_progress WHERE user_id = ? AND topic_id IN ({placeholders})",
            (user_id, *topic_ids),
        ) as cur:
            rows = await cur.fetchall()
    return {row[1]: UserGrammarProgress.from_row(row) for row in rows}


async def get_user_grammar_progress(
    user_id: int, topic_id: int
) -> Optional[UserGrammarProgress]:
    async with get_db() as db:
        async with db.execute(
            "SELECT user_id, topic_id, interval_days, ease_factor, next_review_at, "
            "correct_count, incorrect_count "
            "FROM user_grammar_progress WHERE user_id = ? AND topic_id = ?",
            (user_id, topic_id),
        ) as cur:
            row = await cur.fetchone()
    return UserGrammarProgress.from_row(row) if row else None


async def upsert_grammar_progress(
    user_id: int,
    topic_id: int,
    interval_days: int,
    ease_factor: float,
    next_review_at: datetime,
    correct: int,
    incorrect: int,
) -> None:
    async with get_db() as db:
        await db.execute(
            """
            INSERT INTO user_grammar_progress
                (user_id, topic_id, interval_days, ease_factor, next_review_at,
                 correct_count, incorrect_count)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id, topic_id) DO UPDATE SET
                interval_days   = excluded.interval_days,
                ease_factor     = excluded.ease_factor,
                next_review_at  = excluded.next_review_at,
                correct_count   = correct_count   + excluded.correct_count,
                incorrect_count = incorrect_count + excluded.incorrect_count
            """,
            (
                user_id,
                topic_id,
                interval_days,
                ease_factor,
                next_review_at.isoformat(),
                correct,
                incorrect,
            ),
        )
        await db.commit()


async def get_due_grammar_topics(user_id: int, level: str) -> list[GrammarTopic]:
    """Return topics for a level that have a review due (or have never been studied)."""
    now = datetime.now(timezone.utc).isoformat()
    async with get_db() as db:
        # Topics that either have no progress row, or whose next_review_at has passed
        async with db.execute(
            """
            SELECT t.id, t.level, t.title, t.explanation, t.order_num
            FROM grammar_topics t
            LEFT JOIN user_grammar_progress p ON t.id = p.topic_id AND p.user_id = ?
            WHERE t.level = ?
              AND (p.topic_id IS NULL OR p.next_review_at <= ?)
            ORDER BY t.order_num
            """,
            (user_id, level, now),
        ) as cur:
            rows = await cur.fetchall()
    return [GrammarTopic.from_row(r) for r in rows]
