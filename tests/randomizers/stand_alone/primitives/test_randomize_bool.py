import pytest
from simplibs.randomize.randomizers.stand_alone.primitives.randomize_bool import randomize_bool
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_bool_default():
    """Verifies default behavior returns a boolean value."""
    result = randomize_bool()
    assert isinstance(result, bool)


def test_randomize_bool_extremes():
    """Verifies boundary probabilities always yield the expected certainty."""
    assert randomize_bool(true_probability=1.0) is True
    assert randomize_bool(true_probability=0.0) is False


def test_randomize_bool_invalid_type_raises_error():
    """Verifies that non-float probability type raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_bool(true_probability=1)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_bool_out_of_range_raises_error():
    """Verifies that probability outside 0.0-1.0 range raises unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_bool(true_probability=1.5)

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_bool(true_probability=-0.1)

    assert isinstance(exc_info.value, RandomizeError)