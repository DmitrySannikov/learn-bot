"""Integration tests for SqliteStorage (FSM persistence layer)."""

import pytest
from aiogram.fsm.storage.base import StorageKey

from database.storage import SqliteStorage

KEY = StorageKey(bot_id=1, chat_id=100, user_id=200)
OTHER_KEY = StorageKey(bot_id=1, chat_id=100, user_id=201)


@pytest.fixture
async def storage(tmp_db):
    s = SqliteStorage()
    yield s
    await s.close()


# ── state ──────────────────────────────────────────────────────────────────────


class TestState:
    async def test_unknown_key_returns_none(self, storage):
        assert await storage.get_state(KEY) is None

    async def test_set_and_get_round_trip(self, storage):
        await storage.set_state(KEY, "AddWord:waiting_word")
        assert await storage.get_state(KEY) == "AddWord:waiting_word"

    async def test_overwrite_state(self, storage):
        await storage.set_state(KEY, "AddWord:waiting_word")
        await storage.set_state(KEY, "Review:showing_card")
        assert await storage.get_state(KEY) == "Review:showing_card"

    async def test_set_none_clears_state(self, storage):
        await storage.set_state(KEY, "AddWord:waiting_word")
        await storage.set_state(KEY, None)
        assert await storage.get_state(KEY) is None

    async def test_states_are_isolated_per_key(self, storage):
        await storage.set_state(KEY, "AddWord:waiting_word")
        assert await storage.get_state(OTHER_KEY) is None


# ── data ───────────────────────────────────────────────────────────────────────


class TestData:
    async def test_unknown_key_returns_empty_dict(self, storage):
        assert await storage.get_data(KEY) == {}

    async def test_set_and_get_round_trip(self, storage):
        payload = {"word": "hello", "step": 1, "flag": True}
        await storage.set_data(KEY, payload)
        assert await storage.get_data(KEY) == payload

    async def test_overwrite_data(self, storage):
        await storage.set_data(KEY, {"foo": "bar"})
        await storage.set_data(KEY, {"baz": "qux"})
        assert await storage.get_data(KEY) == {"baz": "qux"}

    async def test_data_is_isolated_per_key(self, storage):
        await storage.set_data(KEY, {"x": 1})
        assert await storage.get_data(OTHER_KEY) == {}

    async def test_nested_data_survives_json_round_trip(self, storage):
        payload = {"nested": {"list": [1, 2, 3], "flag": False}}
        await storage.set_data(KEY, payload)
        assert await storage.get_data(KEY) == payload


# ── combined state + data ──────────────────────────────────────────────────────


class TestStateAndDataIndependence:
    async def test_state_and_data_coexist_on_same_key(self, storage):
        await storage.set_state(KEY, "SomeState:step")
        await storage.set_data(KEY, {"value": 42})
        assert await storage.get_state(KEY) == "SomeState:step"
        assert await storage.get_data(KEY) == {"value": 42}
