import pytest
from datetime import time
from simplibs.randomize.randomizers.stand_alone.temporal.randomize_time import randomize_time
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_time_default():
    """Verifies default behavior returns a valid time object with hours within 0-23."""
    result = randomize_time()
    assert isinstance(result, time)
    assert 0 <= result.hour <= 23
    assert 0 <= result.minute <= 59
    assert 0 <= result.second <= 59


def test_randomize_time_custom_hour_bounds():
    """Verifies successful generation within a constrained hour window."""
    result = randomize_time(min_hour=8, max_hour=17)
    assert isinstance(result, time)
    assert 8 <= result.hour <= 17


def test_randomize_time_single_hour():
    """Verifies generation when min_hour equals max_hour."""
    result = randomize_time(min_hour=12, max_hour=12)
    assert isinstance(result, time)
    assert result.hour == 12


def test_randomize_time_invalid_types_raises_error():
    """Verifies that non-integer hour types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_time(min_hour=8.5)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_time_out_of_range_raises_error():
    """Verifies that hours outside the 0-23 range raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_time(min_hour=-1)

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_time(max_hour=24)

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_time_invalid_constraints_raises_error():
    """Verifies that min_hour greater than max_hour raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_time(min_hour=15, max_hour=10)

    assert isinstance(exc_info.value, RandomizeError)