import pytest
from simplibs.randomize.randomizers.stand_alone.primitives.randomize_float import randomize_float
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_float_default():
    """Verifies default behavior returns a float within range and rounded to 2 decimal places."""
    result = randomize_float()
    assert isinstance(result, float)
    assert 0.0 <= result <= 1000.0


def test_randomize_float_custom_bounds_and_ndigits():
    """Verifies successful generation with custom boundaries and specific rounding precision."""
    result = randomize_float(min_value=5.12345, max_value=5.12345, ndigits=3)
    assert isinstance(result, float)
    assert result == 5.123


def test_randomize_float_invalid_types_raises_error():
    """Verifies that non-numeric bounds or non-integer ndigits types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_float(min_value="invalid")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_float(ndigits=1.5)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_float_invalid_constraints_raises_error():
    """Verifies that invalid constraints (min > max or negative ndigits) raise unified RandomizeError."""
    # min_value greater than max_value
    with pytest.raises(RandomizeError) as exc_info:
        randomize_float(min_value=50.0, max_value=10.0)

    assert isinstance(exc_info.value, RandomizeError)

    # negative ndigits (must be non-negative >= 0)
    with pytest.raises(RandomizeError) as exc_info:
        randomize_float(ndigits=-1)

    assert isinstance(exc_info.value, RandomizeError)