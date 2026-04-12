import os

# Must be set before any project module is imported, because config.py reads
# BOT_TOKEN eagerly at import time.
os.environ.setdefault("BOT_TOKEN", "test:DUMMY_TOKEN")

from unittest.mock import AsyncMock, patch

import pytest

from database.db import init_db


@pytest.fixture
async def tmp_db(tmp_path):
    """Spin up an isolated SQLite database for each test.

    Patches DB_PATH in every module that reads it at call-time so all
    production code transparently uses the temp file.  Grammar seeding is
    skipped to keep tests fast.
    """
    db_file = tmp_path / "test.db"
    with (
        patch("database.db.DB_PATH", db_file),
        patch("database.storage.DB_PATH", db_file),
        patch("database.db._seed_grammar", new=AsyncMock()),
    ):
        await init_db()
        yield db_file
