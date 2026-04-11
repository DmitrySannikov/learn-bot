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
    created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);
"""

CREATE_INDEX = """
CREATE INDEX IF NOT EXISTS idx_words_user_review
    ON words(user_id, next_review_at);
"""


async def init_db() -> None:
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(CREATE_WORDS_TABLE)
        await db.execute(CREATE_INDEX)
        await db.commit()


def get_db() -> aiosqlite.Connection:
    return aiosqlite.connect(DB_PATH)
