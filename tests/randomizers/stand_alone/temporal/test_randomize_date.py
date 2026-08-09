import pytest
from datetime import date
from simplibs.randomize.randomizers.stand_alone.temporal.randomize_date import randomize_date
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_date_default():
    """Verifies default behavior returns a date within the default range (2020-01-01 to 2025-12-31)."""
    result = randomize_date()
    assert isinstance(result, date)
    assert not isinstance(result, date) or type(result) is date  # strict date instance check if needed
    assert date(2020, 1, 1) <= result <= date(2025, 12, 31)


def test_randomize_date_custom_range():
    """Verifies successful generation within custom start and end boundaries."""
    start = date(2023, 5, 1)
    end = date(2023, 5, 10)
    result = randomize_date(start=start, end=end)

    assert isinstance(result, date)
    assert start <= result <= end


def test_randomize_date_equal_bounds():
    """Verifies that equal start and end dates always return that exact date."""
    target_date = date(2026, 6, 6)
    result = randomize_date(start=target_date, end=target_date)

    assert isinstance(result, date)
    assert result == target_date


def test_randomize_date_invalid_types_raises_error():
    """Verifies that non-date bounds (or datetime objects) raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_date(start="2020-01-01")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    # datetime is a subclass of date in Python, but strict type check expects exact date
    with pytest.raises(RandomizeError) as exc_info:
        from datetime import datetime
        randomize_date(end=datetime(2025, 12, 31, 23, 59, 59))  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_date_invalid_constraints_raises_error():
    """Verifies that start date later than end date raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_date(start=date(2025, 1, 1), end=date(2020, 1, 1))

    assert isinstance(exc_info.value, RandomizeError)