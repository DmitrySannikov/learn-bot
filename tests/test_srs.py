from datetime import datetime, timezone

import pytest

from services.srs import (
    DEFAULT_EASE,
    MIN_EASE,
    calculate_next_review,
    next_review_datetime,
    process_answer,
)


class TestCalculateNextReview:
    def test_quality_below_3_resets_interval_to_1(self):
        interval, _ = calculate_next_review(10, 2.5, 2)
        assert interval == 1

    def test_quality_below_3_decreases_ease(self):
        _, ease = calculate_next_review(10, 2.5, 2)
        assert ease == pytest.approx(2.3)

    def test_quality_below_3_ease_floored_at_min(self):
        _, ease = calculate_next_review(10, MIN_EASE + 0.05, 0)
        assert ease == pytest.approx(MIN_EASE)

    def test_quality_3_interval_0_becomes_1(self):
        interval, _ = calculate_next_review(0, 2.5, 3)
        assert interval == 1

    def test_quality_3_interval_1_becomes_6(self):
        interval, _ = calculate_next_review(1, 2.5, 3)
        assert interval == 6

    def test_quality_5_interval_scales_by_ease(self):
        interval, _ = calculate_next_review(6, 2.5, 5)
        assert interval == round(6 * 2.5)

    def test_quality_5_ease_increases(self):
        _, ease = calculate_next_review(6, 2.5, 5)
        assert ease > 2.5

    def test_quality_3_ease_slightly_decreases(self):
        _, ease = calculate_next_review(6, 2.5, 3)
        assert ease < 2.5

    def test_ease_never_drops_below_min(self):
        _, ease = calculate_next_review(0, MIN_EASE, 0)
        assert ease >= MIN_EASE

    def test_quality_4_correct_after_hesitation(self):
        # ease = 2.5 + 0.1 - (5-4)*(0.08 + (5-4)*0.02) = 2.5 + 0.1 - 0.10 = 2.5
        interval, ease = calculate_next_review(1, DEFAULT_EASE, 4)
        assert interval == 6
        assert ease == pytest.approx(2.5)


class TestProcessAnswer:
    def test_correct_maps_to_quality_4(self):
        interval, ease, _ = process_answer(1, DEFAULT_EASE, correct=True)
        expected_interval, expected_ease = calculate_next_review(1, DEFAULT_EASE, 4)
        assert interval == expected_interval
        assert ease == pytest.approx(expected_ease)

    def test_incorrect_maps_to_quality_1(self):
        interval, ease, _ = process_answer(6, DEFAULT_EASE, correct=False)
        expected_interval, expected_ease = calculate_next_review(6, DEFAULT_EASE, 1)
        assert interval == expected_interval
        assert ease == pytest.approx(expected_ease)

    def test_explicit_quality_overrides_boolean(self):
        interval, ease, _ = process_answer(6, DEFAULT_EASE, correct=True, quality=0)
        expected_interval, expected_ease = calculate_next_review(6, DEFAULT_EASE, 0)
        assert interval == expected_interval
        assert ease == pytest.approx(expected_ease)

    def test_returns_timezone_aware_datetime(self):
        _, _, next_dt = process_answer(0, DEFAULT_EASE, correct=True)
        assert next_dt.tzinfo is not None

    def test_next_review_is_in_the_future(self):
        _, _, next_dt = process_answer(1, DEFAULT_EASE, correct=True)
        assert next_dt > datetime.now(timezone.utc)


class TestNextReviewDatetime:
    def test_returns_future_datetime_for_positive_days(self):
        dt = next_review_datetime(1)
        assert dt > datetime.now(timezone.utc)

    def test_zero_days_is_approximately_now(self):
        before = datetime.now(timezone.utc)
        dt = next_review_datetime(0)
        after = datetime.now(timezone.utc)
        assert before <= dt <= after

    def test_result_is_timezone_aware(self):
        dt = next_review_datetime(7)
        assert dt.tzinfo is not None
