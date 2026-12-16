from datetime import datetime, timedelta, timezone
from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.temporal._validations.datetime import validate_start_end_same_awareness

NAIVE = datetime(2020, 1, 1)
NAIVE_END = datetime(2025, 12, 31)
AWARE = datetime(2020, 1, 1, tzinfo=timezone.utc)
AWARE_END = datetime(2025, 12, 31, tzinfo=timezone(timedelta(hours=2)))

MIXED = [(AWARE, NAIVE_END), (NAIVE, AWARE_END)]
MIXED_IDS = ["aware-start-naive-end", "naive-start-aware-end"]


@pytest.mark.parametrize(("start", "end"), MIXED, ids=MIXED_IDS)
def test_validate_start_end_same_awareness_contract(subtests: Any, start: datetime, end: datetime) -> None:
    start_kind = "timezone-aware" if start.utcoffset() is not None else "naive"
    end_kind = "timezone-aware" if end.utcoffset() is not None else "naive"

    exc = assert_exception_function(
        subtests,
        validate_start_end_same_awareness,
        invalid_params=(start, end),
        valid_params=(NAIVE, NAIVE_END),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR",
        label="start vs end",
        value=(start, end),
        problem=(
            "One of start and end has a timezone and the other has none.",
            f"start: {start_kind}, end: {end_kind}.",
        ),
        expected="Both bounds naive, or both bounds timezone-aware.",
        how_to_fix=(
            "Give both bounds a timezone, or none of them.",
            "Example: randomize_datetime(start=datetime(2020, 1, 1, tzinfo=timezone.utc), end=datetime(2025, 12, 31, tzinfo=timezone.utc))",
        ),
        context="Validation of the interval boundaries in randomize_datetime().",
        exception=TypeError,
        verbose=False,
    )

    assert isinstance(exc, TypeError)


@pytest.mark.parametrize(
    ("start", "end"),
    [(NAIVE, NAIVE_END), (AWARE, AWARE_END), (AWARE, AWARE)],
    ids=["both-naive", "both-aware-different-zones", "both-aware-same-zone"],
)
def test_two_naive_or_two_aware_bounds_pass(start: datetime, end: datetime) -> None:
    validate_start_end_same_awareness(start, end)
