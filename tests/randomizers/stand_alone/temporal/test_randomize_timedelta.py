import pytest
from datetime import timedelta
from simplibs.randomize.randomizers.stand_alone.temporal.randomize_timedelta import randomize_timedelta
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_timedelta_default():
    """Verifies default behavior returns a timedelta within default range (0 to 30 days in seconds)."""
    result = randomize_timedelta()
    assert isinstance(result, timedelta)
    assert timedelta(seconds=0) <= result <= timedelta(seconds=60 * 60 * 24 * 30)


def test_randomize_timedelta_custom_bounds():
    """Verifies successful generation with custom fixed or bounded duration in seconds."""
    result = randomize_timedelta(min_seconds=3600, max_seconds=3600)
    assert isinstance(result, timedelta)
    assert result == timedelta(seconds=3600)


def test_randomize_timedelta_zero_duration():
    """Verifies zero bounds produce a zero timedelta."""
    result = randomize_timedelta(min_seconds=0, max_seconds=0)
    assert isinstance(result, timedelta)
    assert result == timedelta(0)


def test_randomize_timedelta_invalid_types_raises_error():
    """Verifies that non-integer boundary types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_timedelta(min_seconds=10.5)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_timedelta_invalid_constraints_raises_error():
    """Verifies that invalid constraints (negative seconds or min > max) raise unified RandomizeError."""
    # min_seconds greater than max_seconds
    with pytest.raises(RandomizeError) as exc_info:
        randomize_timedelta(min_seconds=100, max_seconds=50)

    assert isinstance(exc_info.value, RandomizeError)

    # negative seconds
    with pytest.raises(RandomizeError) as exc_info:
        randomize_timedelta(min_seconds=-10, max_seconds=100)

    assert isinstance(exc_info.value, RandomizeError)