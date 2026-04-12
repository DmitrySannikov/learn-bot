import json
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import aiosqlite

from config import DB_PATH

CREATE_WORDS_TABLE = """
CREATE TABLE IF NOT EXISTS words (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL,
    word            TEXT    NOT NULL,
    translation     TEXT    NOT NULL,
    example         TEXT,
    interval_days   INTEGER NOT NULL DEFAULT 0,
    ease_factor     REAL    NOT NULL DEFAULT 2.5,
    next_review_at  TEXT    NOT NULL,
    correct_count   INTEGER NOT NULL DEFAULT 0,
    incorrect_count INTEGER NOT NULL DEFAULT 0,
    created_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    tags            TEXT
);
"""

CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    user_id                   INTEGER PRIMARY KEY,
    streak                    INTEGER NOT NULL DEFAULT 0,
    last_review_date          TEXT,
    daily_goal                INTEGER NOT NULL DEFAULT 10,
    reminder_enabled          INTEGER NOT NULL DEFAULT 0,
    reminder_time             TEXT    NOT NULL DEFAULT '09:00',
    grammar_reminder_enabled  INTEGER NOT NULL DEFAULT 0,
    grammar_reminder_time     TEXT    NOT NULL DEFAULT '09:00'
);
"""

CREATE_FSM_TABLE = """
CREATE TABLE IF NOT EXISTS fsm_data (
    key   TEXT PRIMARY KEY,
    state TEXT,
    data  TEXT
);
"""

CREATE_INDEX = """
CREATE INDEX IF NOT EXISTS idx_words_user_review
    ON words(user_id, next_review_at);
"""

CREATE_INDEX_EXERCISES_TOPIC = """
CREATE INDEX IF NOT EXISTS idx_grammar_exercises_topic
    ON grammar_exercises(topic_id);
"""

CREATE_INDEX_GRAMMAR_PROGRESS_USER = """
CREATE INDEX IF NOT EXISTS idx_grammar_progress_user
    ON user_grammar_progress(user_id);
"""

ADD_TAGS_COLUMN = """
ALTER TABLE words ADD COLUMN tags TEXT;
"""

ADD_GRAMMAR_REMINDER_ENABLED_COLUMN = """
ALTER TABLE users ADD COLUMN grammar_reminder_enabled INTEGER NOT NULL DEFAULT 0;
"""

ADD_GRAMMAR_REMINDER_TIME_COLUMN = """
ALTER TABLE users ADD COLUMN grammar_reminder_time TEXT NOT NULL DEFAULT '09:00';
"""

CREATE_GRAMMAR_TOPICS_TABLE = """
CREATE TABLE IF NOT EXISTS grammar_topics (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    level       TEXT    NOT NULL,
    title       TEXT    NOT NULL,
    explanation TEXT    NOT NULL,
    order_num   INTEGER NOT NULL DEFAULT 0
);
"""

CREATE_GRAMMAR_EXERCISES_TABLE = """
CREATE TABLE IF NOT EXISTS grammar_exercises (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    topic_id    INTEGER NOT NULL REFERENCES grammar_topics(id),
    question    TEXT    NOT NULL,
    options     TEXT    NOT NULL,
    correct_idx INTEGER NOT NULL,
    hint        TEXT    NOT NULL
);
"""

CREATE_USER_GRAMMAR_PROGRESS_TABLE = """
CREATE TABLE IF NOT EXISTS user_grammar_progress (
    user_id         INTEGER NOT NULL,
    topic_id        INTEGER NOT NULL REFERENCES grammar_topics(id),
    interval_days   INTEGER NOT NULL DEFAULT 0,
    ease_factor     REAL    NOT NULL DEFAULT 2.5,
    next_review_at  TEXT    NOT NULL DEFAULT (datetime('now')),
    correct_count   INTEGER NOT NULL DEFAULT 0,
    incorrect_count INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (user_id, topic_id)
);
"""


async def _seed_grammar(db: aiosqlite.Connection) -> None:
    """Insert B2 grammar topics and exercises on first run."""
    async with db.execute("SELECT COUNT(*) FROM grammar_topics") as cur:
        row = await cur.fetchone()
    if row and row[0] > 0:
        return

    from data.grammar_b2 import TOPICS  # local import to avoid circular deps at module level

    for topic in TOPICS:
        explanation_json = json.dumps(topic["explanation"], ensure_ascii=False)
        cursor = await db.execute(
            """
            INSERT INTO grammar_topics (level, title, explanation, order_num)
            VALUES (?, ?, ?, ?)
            """,
            (topic["level"], topic["title"], explanation_json, topic["order_num"]),
        )
        topic_id = cursor.lastrowid
        for ex in topic["exercises"]:
            await db.execute(
                """
                INSERT INTO grammar_exercises (topic_id, question, options, correct_idx, hint)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    topic_id,
                    ex["question"],
                    json.dumps(ex["options"], ensure_ascii=False),
                    ex["correct"],
                    ex["hint"],
                ),
            )
    await db.commit()


async def init_db() -> None:
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(CREATE_WORDS_TABLE)
        await db.execute(CREATE_USERS_TABLE)
        await db.execute(CREATE_FSM_TABLE)
        await db.execute(CREATE_INDEX)
        await db.execute(CREATE_GRAMMAR_TOPICS_TABLE)
        await db.execute(CREATE_GRAMMAR_EXERCISES_TABLE)
        await db.execute(CREATE_USER_GRAMMAR_PROGRESS_TABLE)
        await db.execute(CREATE_INDEX_EXERCISES_TOPIC)
        await db.execute(CREATE_INDEX_GRAMMAR_PROGRESS_USER)

        # Migration: add tags column if it doesn't exist yet
        async with db.execute("PRAGMA table_info(words)") as cur:
            columns = [row[1] for row in await cur.fetchall()]
        if "tags" not in columns:
            await db.execute(ADD_TAGS_COLUMN)

        # Migration: add grammar reminder columns if they don't exist yet
        async with db.execute("PRAGMA table_info(users)") as cur:
            user_columns = [row[1] for row in await cur.fetchall()]
        if "grammar_reminder_enabled" not in user_columns:
            await db.execute(ADD_GRAMMAR_REMINDER_ENABLED_COLUMN)
        if "grammar_reminder_time" not in user_columns:
            await db.execute(ADD_GRAMMAR_REMINDER_TIME_COLUMN)

        await db.commit()

        await _seed_grammar(db)


@asynccontextmanager
async def get_db() -> AsyncIterator[aiosqlite.Connection]:
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON")
        yield db
