"""Integration tests for database/models.py.

Each test gets a fresh, empty SQLite database via the `tmp_db` fixture
defined in conftest.py.  Grammar seeding is skipped so tests remain fast.
"""

from datetime import datetime, timedelta, timezone

import pytest

from database.models import (
    add_word,
    count_words,
    delete_word,
    get_all_tags,
    get_all_words,
    get_due_words,
    get_stats,
    get_user,
    get_users_with_grammar_reminders_due,
    get_users_with_reminders_due,
    get_word_by_id,
    update_streak,
    update_user_grammar_reminder,
    update_user_reminder,
    update_word,
    update_word_review,
    upsert_user,
)

USER_ID = 1
OTHER_USER = 2


# ── fixtures ──────────────────────────────────────────────────────────────────


@pytest.fixture
async def user(tmp_db):
    await upsert_user(USER_ID)
    return USER_ID


@pytest.fixture
async def word_id(user):
    return await add_word(
        user_id=USER_ID,
        word="hello",
        translation="привет",
        example="Hello world",
        tags="greeting,B2",
    )


# ── word CRUD ─────────────────────────────────────────────────────────────────


class TestAddWord:
    async def test_returns_positive_integer_id(self, user):
        wid = await add_word(USER_ID, "test", "тест", None)
        assert isinstance(wid, int)
        assert wid > 0

    async def test_word_and_translation_are_stripped(self, user):
        wid = await add_word(USER_ID, "  spaced  ", "  пробел  ", None)
        word = await get_word_by_id(wid, USER_ID)
        assert word is not None
        assert word.word == "spaced"
        assert word.translation == "пробел"

    async def test_tags_are_stored(self, word_id):
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.tags == "greeting,B2"


class TestGetWordById:
    async def test_returns_correct_word(self, word_id):
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.word == "hello"
        assert word.translation == "привет"
        assert word.example == "Hello world"

    async def test_wrong_user_returns_none(self, word_id):
        word = await get_word_by_id(word_id, OTHER_USER)
        assert word is None

    async def test_nonexistent_id_returns_none(self, user):
        word = await get_word_by_id(9999, USER_ID)
        assert word is None


class TestCountAndListWords:
    async def test_count_empty(self, user):
        assert await count_words(USER_ID) == 0

    async def test_count_increments_on_add(self, user):
        await add_word(USER_ID, "one", "один", None)
        await add_word(USER_ID, "two", "два", None)
        assert await count_words(USER_ID) == 2

    async def test_count_is_per_user(self, user):
        await upsert_user(OTHER_USER)
        await add_word(OTHER_USER, "other", "другой", None)
        assert await count_words(USER_ID) == 0

    async def test_get_all_words_returns_added(self, word_id):
        words = await get_all_words(USER_ID)
        assert len(words) == 1
        assert words[0].word == "hello"

    async def test_pagination_limit(self, user):
        for i in range(5):
            await add_word(USER_ID, f"word{i}", f"слово{i}", None)
        page = await get_all_words(USER_ID, offset=0, limit=3)
        assert len(page) == 3

    async def test_pagination_offset(self, user):
        for i in range(5):
            await add_word(USER_ID, f"word{i}", f"слово{i}", None)
        page = await get_all_words(USER_ID, offset=3, limit=10)
        assert len(page) == 2


class TestDeleteWord:
    async def test_delete_existing_returns_true(self, word_id):
        deleted = await delete_word(word_id, USER_ID)
        assert deleted is True
        assert await get_word_by_id(word_id, USER_ID) is None

    async def test_delete_wrong_user_returns_false(self, word_id):
        deleted = await delete_word(word_id, OTHER_USER)
        assert deleted is False
        assert await get_word_by_id(word_id, USER_ID) is not None

    async def test_delete_nonexistent_returns_false(self, user):
        assert await delete_word(9999, USER_ID) is False


class TestUpdateWord:
    async def test_update_translation(self, word_id):
        assert await update_word(word_id, USER_ID, translation="мир") is True
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.translation == "мир"

    async def test_update_word_text(self, word_id):
        assert await update_word(word_id, USER_ID, word="hi") is True
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.word == "hi"

    async def test_update_tags(self, word_id):
        assert await update_word(word_id, USER_ID, tags="new_tag") is True
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.tags == "new_tag"

    async def test_clear_example(self, word_id):
        assert await update_word(word_id, USER_ID, example=None) is True
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.example is None

    async def test_no_fields_returns_false(self, word_id):
        assert await update_word(word_id, USER_ID) is False

    async def test_wrong_user_returns_false(self, word_id):
        assert await update_word(word_id, OTHER_USER, translation="x") is False


class TestDueWords:
    async def test_newly_added_word_is_immediately_due(self, word_id):
        words = await get_due_words(USER_ID)
        assert any(w.id == word_id for w in words)

    async def test_future_word_is_not_due(self, user):
        wid = await add_word(USER_ID, "future", "будущее", None)
        future = datetime.now(timezone.utc) + timedelta(days=10)
        await update_word_review(wid, USER_ID, 10, 2.5, future, correct=True)
        due_ids = {w.id for w in await get_due_words(USER_ID)}
        assert wid not in due_ids

    async def test_filter_by_tag_includes_match(self, user):
        wid = await add_word(USER_ID, "tagged", "помеченный", None, tags="grammar")
        due_ids = {w.id for w in await get_due_words(USER_ID, tag="grammar")}
        assert wid in due_ids

    async def test_filter_by_tag_excludes_other_tags(self, user):
        wid = await add_word(USER_ID, "untagged", "непомеченный", None, tags="verb")
        due_ids = {w.id for w in await get_due_words(USER_ID, tag="grammar")}
        assert wid not in due_ids


class TestTags:
    async def test_all_tags_deduped_and_sorted(self, user):
        await add_word(USER_ID, "w1", "t1", None, tags="grammar,B2")
        await add_word(USER_ID, "w2", "t2", None, tags="verb,B2")
        tags = await get_all_tags(USER_ID)
        assert tags == sorted({"grammar", "B2", "verb"})

    async def test_no_tags_returns_empty_list(self, user):
        await add_word(USER_ID, "w1", "t1", None)
        assert await get_all_tags(USER_ID) == []


# ── stats ─────────────────────────────────────────────────────────────────────


class TestStats:
    async def test_empty_user(self, user):
        stats = await get_stats(USER_ID)
        assert stats == {"total": 0, "due": 0, "mastered": 0, "correct": 0, "incorrect": 0}

    async def test_total_and_due_after_add(self, word_id):
        stats = await get_stats(USER_ID)
        assert stats["total"] == 1
        assert stats["due"] == 1

    async def test_mastered_threshold_is_21_days(self, user):
        wid = await add_word(USER_ID, "master", "мастер", None)
        await update_word_review(
            wid, USER_ID, 21, 2.5,
            datetime.now(timezone.utc) + timedelta(days=21),
            correct=True,
        )
        assert (await get_stats(USER_ID))["mastered"] == 1

    async def test_correct_and_incorrect_counts(self, user):
        wid = await add_word(USER_ID, "w", "с", None)
        future = datetime.now(timezone.utc) + timedelta(days=1)
        await update_word_review(wid, USER_ID, 1, 2.5, future, correct=True)
        await update_word_review(wid, USER_ID, 1, 2.5, future, correct=False)
        stats = await get_stats(USER_ID)
        assert stats["correct"] == 1
        assert stats["incorrect"] == 1


# ── user & streak ─────────────────────────────────────────────────────────────


class TestUser:
    async def test_upsert_creates_user_with_defaults(self, tmp_db):
        await upsert_user(USER_ID)
        user = await get_user(USER_ID)
        assert user is not None
        assert user.user_id == USER_ID
        assert user.streak == 0
        assert user.daily_goal == 10

    async def test_upsert_is_idempotent(self, tmp_db):
        await upsert_user(USER_ID)
        await upsert_user(USER_ID)
        assert await get_user(USER_ID) is not None

    async def test_get_nonexistent_user_returns_none(self, tmp_db):
        assert await get_user(9999) is None


class TestStreak:
    async def test_first_review_sets_streak_to_1(self, user):
        streak = await update_streak(USER_ID)
        assert streak == 1

    async def test_calling_twice_same_day_is_idempotent(self, user):
        streak1 = await update_streak(USER_ID)
        streak2 = await update_streak(USER_ID)
        assert streak1 == streak2 == 1

    async def test_update_streak_creates_user_if_missing(self, tmp_db):
        streak = await update_streak(USER_ID)
        assert streak == 1
        assert await get_user(USER_ID) is not None


# ── update_word_review ────────────────────────────────────────────────────────


class TestUpdateWordReview:
    async def test_persists_interval_ease_and_next_review(self, word_id):
        future = datetime.now(timezone.utc) + timedelta(days=6)
        await update_word_review(word_id, USER_ID, 6, 2.6, future, correct=True)
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.interval_days == 6
        assert abs(word.ease_factor - 2.6) < 1e-9
        # next_review_at should be within a second of what we passed
        assert abs((word.next_review_at - future).total_seconds()) < 1

    async def test_correct_answer_increments_correct_count(self, word_id):
        future = datetime.now(timezone.utc) + timedelta(days=1)
        await update_word_review(word_id, USER_ID, 1, 2.5, future, correct=True)
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.correct_count == 1
        assert word.incorrect_count == 0

    async def test_incorrect_answer_increments_incorrect_count(self, word_id):
        future = datetime.now(timezone.utc) + timedelta(days=1)
        await update_word_review(word_id, USER_ID, 1, 2.5, future, correct=False)
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.incorrect_count == 1
        assert word.correct_count == 0

    async def test_counts_accumulate_across_multiple_reviews(self, word_id):
        future = datetime.now(timezone.utc) + timedelta(days=1)
        await update_word_review(word_id, USER_ID, 1, 2.5, future, correct=True)
        await update_word_review(word_id, USER_ID, 1, 2.5, future, correct=True)
        await update_word_review(word_id, USER_ID, 1, 2.5, future, correct=False)
        word = await get_word_by_id(word_id, USER_ID)
        assert word is not None
        assert word.correct_count == 2
        assert word.incorrect_count == 1


# ── reminders ─────────────────────────────────────────────────────────────────


class TestUserReminder:
    async def test_enable_reminder(self, user):
        await update_user_reminder(USER_ID, enabled=True, reminder_time="08:30")
        u = await get_user(USER_ID)
        assert u is not None
        assert u.reminder_enabled is True
        assert u.reminder_time == "08:30"

    async def test_disable_reminder(self, user):
        await update_user_reminder(USER_ID, enabled=True, reminder_time="08:30")
        await update_user_reminder(USER_ID, enabled=False, reminder_time="08:30")
        u = await get_user(USER_ID)
        assert u is not None
        assert u.reminder_enabled is False

    async def test_update_reminder_upserts_new_user(self, tmp_db):
        await update_user_reminder(USER_ID, enabled=True, reminder_time="09:00")
        u = await get_user(USER_ID)
        assert u is not None
        assert u.reminder_enabled is True

    async def test_get_users_with_reminders_due_returns_matching(self, user):
        await update_user_reminder(USER_ID, enabled=True, reminder_time="09:00")
        result = await get_users_with_reminders_due("09:00")
        assert USER_ID in result

    async def test_get_users_with_reminders_due_excludes_disabled(self, user):
        await update_user_reminder(USER_ID, enabled=False, reminder_time="09:00")
        result = await get_users_with_reminders_due("09:00")
        assert USER_ID not in result

    async def test_get_users_with_reminders_due_excludes_wrong_time(self, user):
        await update_user_reminder(USER_ID, enabled=True, reminder_time="09:00")
        result = await get_users_with_reminders_due("10:00")
        assert USER_ID not in result


class TestGrammarReminder:
    async def test_enable_grammar_reminder(self, user):
        await update_user_grammar_reminder(USER_ID, enabled=True, reminder_time="20:00")
        u = await get_user(USER_ID)
        assert u is not None
        assert u.grammar_reminder_enabled is True
        assert u.grammar_reminder_time == "20:00"

    async def test_disable_grammar_reminder(self, user):
        await update_user_grammar_reminder(USER_ID, enabled=True, reminder_time="20:00")
        await update_user_grammar_reminder(USER_ID, enabled=False, reminder_time="20:00")
        u = await get_user(USER_ID)
        assert u is not None
        assert u.grammar_reminder_enabled is False

    async def test_get_users_with_grammar_reminders_due_returns_matching(self, user):
        await update_user_grammar_reminder(USER_ID, enabled=True, reminder_time="20:00")
        result = await get_users_with_grammar_reminders_due("20:00")
        assert USER_ID in result

    async def test_get_users_with_grammar_reminders_due_excludes_disabled(self, user):
        await update_user_grammar_reminder(USER_ID, enabled=False, reminder_time="20:00")
        result = await get_users_with_grammar_reminders_due("20:00")
        assert USER_ID not in result

    async def test_get_users_with_grammar_reminders_due_excludes_wrong_time(self, user):
        await update_user_grammar_reminder(USER_ID, enabled=True, reminder_time="20:00")
        result = await get_users_with_grammar_reminders_due("21:00")
        assert USER_ID not in result
