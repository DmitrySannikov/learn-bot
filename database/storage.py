"""SQLite-backed FSM storage for aiogram.

Replaces MemoryStorage so FSM state survives bot restarts.

A single persistent connection is opened on the first operation and reused
for all subsequent reads/writes, avoiding the overhead of opening a new file
handle on every incoming message or callback.
"""

from __future__ import annotations

import asyncio
import json
from typing import Any, Dict, Mapping, Optional

from aiogram.fsm.state import State
import aiosqlite
from aiogram.fsm.storage.base import BaseStorage, StateType, StorageKey

from config import DB_PATH


class SqliteStorage(BaseStorage):
    """Persistent aiosqlite-based FSM storage compatible with aiogram 3.x."""

    def __init__(self) -> None:
        self._db: Optional[aiosqlite.Connection] = None
        self._lock = asyncio.Lock()

    async def _get_db(self) -> aiosqlite.Connection:
        if self._db is None:
            async with self._lock:
                if self._db is None:
                    self._db = await aiosqlite.connect(DB_PATH)
        return self._db

    @staticmethod
    def _key(key: StorageKey) -> str:
        return f"{key.bot_id}:{key.chat_id}:{key.user_id}"

    async def set_state(self, key: StorageKey, state: StateType = None) -> None:
        state_str = state.state if isinstance(state, State) else (state or None)
        db = await self._get_db()
        await db.execute(
            """
            INSERT INTO fsm_data (key, state)
            VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET state = excluded.state
            """,
            (self._key(key), state_str),
        )
        await db.commit()

    async def get_state(self, key: StorageKey) -> Optional[str]:
        db = await self._get_db()
        async with db.execute(
            "SELECT state FROM fsm_data WHERE key = ?", (self._key(key),)
        ) as cur:
            row = await cur.fetchone()
        return row[0] if row else None

    async def set_data(self, key: StorageKey, data: Mapping[str, Any]) -> None:
        db = await self._get_db()
        await db.execute(
            """
            INSERT INTO fsm_data (key, data)
            VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET data = excluded.data
            """,
            (self._key(key), json.dumps(data)),
        )
        await db.commit()

    async def get_data(self, key: StorageKey) -> Dict[str, Any]:
        db = await self._get_db()
        async with db.execute(
            "SELECT data FROM fsm_data WHERE key = ?", (self._key(key),)
        ) as cur:
            row = await cur.fetchone()
        if row and row[0]:
            return json.loads(row[0])
        return {}

    async def close(self) -> None:
        if self._db is not None:
            await self._db.close()
            self._db = None
