import pytest
from datetime import timedelta
from simplibs.randomize.randomizers.stand_alone.temporal.randomize_timedelta import randomize_timedelta
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_timedelta_default() -> None:
    result = randomize_timedelta()
    assert isinstance(result, timedelta)
    assert timedelta(seconds=0) <= result <= timedelta(seconds=60 * 60 * 24 * 30)


def test_randomize_timedelta_custom_bounds() -> None:
    result = randomize_timedelta(min_seconds=3600, max_seconds=3600)
    assert isinstance(result, timedelta)
    assert result == timedelta(seconds=3600)


def test_randomize_timedelta_zero_duration() -> None:
    result = randomize_timedelta(min_seconds=0, max_seconds=0)
    assert isinstance(result, timedelta)
    assert result == timedelta(0)


def test_randomize_timedelta_invalid_types_raises_error() -> None:
    with pytest.raises(RandomizeError) as exc_info:
        randomize_timedelta(min_seconds=10.5)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_timedelta_invalid_constraints_raises_error() -> None:
    # min_seconds greater than max_seconds
    with pytest.raises(RandomizeError) as exc_info:
        randomize_timedelta(min_seconds=100, max_seconds=50)

    assert isinstance(exc_info.value, RandomizeError)

    # negative seconds
    with pytest.raises(RandomizeError) as exc_info:
        randomize_timedelta(min_seconds=-10, max_seconds=100)

    assert isinstance(exc_info.value, RandomizeError)