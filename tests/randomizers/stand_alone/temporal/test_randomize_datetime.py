import pytest
from datetime import datetime, date
from simplibs.randomize.randomizers.stand_alone.temporal.randomize_datetime import randomize_datetime
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_datetime_default():
    """Verifies default behavior returns a datetime within the default range (2020-01-01 to 2025-12-31)."""
    result = randomize_datetime()
    assert isinstance(result, datetime)
    assert type(result) is datetime
    assert datetime(2020, 1, 1) <= result <= datetime(2025, 12, 31)


def test_randomize_datetime_custom_range():
    """Verifies successful generation within custom start and end timestamp boundaries."""
    start = datetime(2023, 5, 1, 10, 0, 0)
    end = datetime(2023, 5, 1, 12, 0, 0)
    result = randomize_datetime(start=start, end=end)

    assert isinstance(result, datetime)
    assert start <= result <= end


def test_randomize_datetime_equal_bounds():
    """Verifies that equal start and end datetimes always return that exact timestamp."""
    target_dt = datetime(2026, 6, 6, 12, 0, 0)
    result = randomize_datetime(start=target_dt, end=target_dt)

    assert isinstance(result, datetime)
    assert result == target_dt


def test_randomize_datetime_invalid_types_raises_error():
    """Verifies that non-datetime bounds (or bare date objects) raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_datetime(start="2020-01-01 00:00:00")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    # date is a base of datetime, but strict type check expects exact datetime
    with pytest.raises(RandomizeError) as exc_info:
        randomize_datetime(end=date(2025, 12, 31))  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_datetime_invalid_constraints_raises_error():
    """Verifies that start datetime later than end datetime raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_datetime(start=datetime(2025, 1, 1), end=datetime(2020, 1, 1))

    assert isinstance(exc_info.value, RandomizeError)