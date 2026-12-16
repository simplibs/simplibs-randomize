import pytest
from simplibs.randomize.randomizers.stand_alone.primitives.randomize_int import randomize_int
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_int_default() -> None:
    result = randomize_int()
    assert isinstance(result, int)
    assert 0 <= result <= 1000


def test_randomize_int_custom_bounds_and_negative() -> None:
    result = randomize_int(min_value=-50, max_value=-10)
    assert isinstance(result, int)
    assert -50 <= result <= -10


def test_randomize_int_equal_bounds() -> None:
    result = randomize_int(min_value=42, max_value=42)
    assert isinstance(result, int)
    assert result == 42


def test_randomize_int_invalid_types_raises_error() -> None:
    with pytest.raises(RandomizeError) as exc_info:
        randomize_int(min_value=0.0)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_int(max_value="100")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_int_invalid_constraints_raises_error() -> None:
    with pytest.raises(RandomizeError) as exc_info:
        randomize_int(min_value=100, max_value=50)

    assert isinstance(exc_info.value, RandomizeError)