import pytest
from simplibs.randomize.randomizers.stand_alone.primitives.randomize_bytes import randomize_bytes
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_bytes_default():
    """Verifies default behavior returns bytes within default length bounds (5-15)."""
    result = randomize_bytes()
    assert isinstance(result, bytes)
    assert 5 <= len(result) <= 15


def test_randomize_bytes_custom_bounds():
    """Verifies successful generation with custom fixed or bounded lengths."""
    result = randomize_bytes(min_length=10, max_length=10)
    assert isinstance(result, bytes)
    assert len(result) == 10


def test_randomize_bytes_zero_length():
    """Verifies zero length bounds produce an empty bytes object."""
    result = randomize_bytes(min_length=0, max_length=0)
    assert isinstance(result, bytes)
    assert len(result) == 0
    assert result == b""


def test_randomize_bytes_invalid_types_raises_error():
    """Verifies that non-integer length types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_bytes(min_length=5.5)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_bytes_invalid_constraints_raises_error():
    """Verifies that invalid bounds (negative or min > max) raise unified RandomizeError."""
    # min_length greater than max_length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_bytes(min_length=10, max_length=5)

    assert isinstance(exc_info.value, RandomizeError)

    # negative length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_bytes(min_length=-1, max_length=5)

    assert isinstance(exc_info.value, RandomizeError)