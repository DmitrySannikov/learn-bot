"""Unit tests for Word and User dataclass helpers.

These tests use plain lists as row stand-ins — aiosqlite.Row supports the
same __getitem__ / __len__ interface, so no real DB connection is needed.
"""

from datetime import datetime, timezone

from database.models import User, Word


def _word_row(tags=None):
    return [
        1,                          # id
        42,                         # user_id
        "hello",                    # word
        "привет",                   # translation
        "Hello world",              # example
        0,                          # interval_days
        2.5,                        # ease_factor
        "2024-01-01T12:00:00",      # next_review_at
        0,                          # correct_count
        0,                          # incorrect_count
        "2024-01-01T10:00:00",      # created_at
        tags,                       # tags
    ]


class TestWordTagList:
    def test_none_tags_returns_empty(self):
        word = Word.from_row(_word_row(tags=None))
        assert word.tag_list() == []

    def test_empty_string_returns_empty(self):
        word = Word.from_row(_word_row(tags=""))
        assert word.tag_list() == []

    def test_single_tag(self):
        word = Word.from_row(_word_row(tags="grammar"))
        assert word.tag_list() == ["grammar"]

    def test_multiple_comma_separated_tags(self):
        word = Word.from_row(_word_row(tags="grammar,verb,B2"))
        assert word.tag_list() == ["grammar", "verb", "B2"]

    def test_tags_with_surrounding_spaces_are_stripped(self):
        word = Word.from_row(_word_row(tags=" foo , bar "))
        assert word.tag_list() == ["foo", "bar"]

    def test_empty_segments_from_trailing_comma_ignored(self):
        word = Word.from_row(_word_row(tags="foo,,bar"))
        assert word.tag_list() == ["foo", "bar"]


class TestWordParseDatetime:
    def test_valid_iso_string_gets_utc_tzinfo(self):
        dt = Word._parse_dt("2024-06-15T10:30:00")
        assert dt.tzinfo == timezone.utc
        assert dt.year == 2024
        assert dt.month == 6
        assert dt.day == 15

    def test_invalid_string_falls_back_to_now(self):
        before = datetime.now(timezone.utc)
        dt = Word._parse_dt("not-a-date")
        after = datetime.now(timezone.utc)
        assert before <= dt <= after

    def test_result_is_always_timezone_aware(self):
        dt = Word._parse_dt("2024-01-01T00:00:00")
        assert dt.tzinfo is not None


class TestWordFromRow:
    def test_short_row_without_tags_column_defaults_to_none(self):
        row_without_tags = _word_row()[:11]  # 11 columns, no tags
        word = Word.from_row(row_without_tags)
        assert word.tags is None

    def test_full_row_preserves_tags(self):
        word = Word.from_row(_word_row(tags="noun"))
        assert word.tags == "noun"

    def test_basic_fields_are_mapped_correctly(self):
        word = Word.from_row(_word_row())
        assert word.id == 1
        assert word.user_id == 42
        assert word.word == "hello"
        assert word.translation == "привет"
        assert word.example == "Hello world"


def _user_full_row():
    return [42, 3, "2024-01-01", 10, 1, "08:00", 1, "20:00"]


def _user_short_row():
    # Simulates a row fetched before the grammar-reminder migration
    return [42, 3, "2024-01-01", 10, 1, "08:00"]


class TestUserFromRow:
    def test_full_row_maps_grammar_fields(self):
        user = User.from_row(_user_full_row())
        assert user.grammar_reminder_enabled is True
        assert user.grammar_reminder_time == "20:00"

    def test_short_row_uses_default_grammar_values(self):
        user = User.from_row(_user_short_row())
        assert user.grammar_reminder_enabled is False
        assert user.grammar_reminder_time == "09:00"

    def test_basic_fields_are_mapped(self):
        user = User.from_row(_user_full_row())
        assert user.user_id == 42
        assert user.streak == 3
        assert user.last_review_date == "2024-01-01"
        assert user.daily_goal == 10
        assert user.reminder_enabled is True
        assert user.reminder_time == "08:00"
