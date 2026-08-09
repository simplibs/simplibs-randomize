import pytest
import string
from simplibs.randomize.randomizers.stand_alone.primitives.randomize_str import randomize_str
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_str_default():
    """Verifies default behavior returns a string within default length bounds (5-15) and default alphabet."""
    result = randomize_str()
    assert isinstance(result, str)
    assert 5 <= len(result) <= 15
    for char in result:
        assert char in (string.ascii_letters + string.digits)


def test_randomize_str_custom_alphabet_and_length():
    """Verifies successful generation with a custom alphabet and fixed length."""
    custom_alphabet = "ABCDEF0123456789"
    result = randomize_str(min_length=8, max_length=8, alphabet=custom_alphabet)
    assert isinstance(result, str)
    assert len(result) == 8
    for char in result:
        assert char in custom_alphabet


def test_randomize_str_zero_length():
    """Verifies zero length bounds produce an empty string."""
    result = randomize_str(min_length=0, max_length=0)
    assert isinstance(result, str)
    assert len(result) == 0
    assert result == ""


def test_randomize_str_invalid_types_raises_error():
    """Verifies that non-integer lengths or non-string alphabet types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_str(min_length="5")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_str(alphabet=123)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_str_invalid_constraints_raises_error():
    """Verifies that invalid bounds (min > max, negative lengths) or empty alphabet raise unified RandomizeError."""
    # min_length greater than max_length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_str(min_length=10, max_length=5)

    assert isinstance(exc_info.value, RandomizeError)

    # negative length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_str(min_length=-1, max_length=5)

    assert isinstance(exc_info.value, RandomizeError)

    # empty alphabet
    with pytest.raises(RandomizeError) as exc_info:
        randomize_str(alphabet="")

    assert isinstance(exc_info.value, RandomizeError)