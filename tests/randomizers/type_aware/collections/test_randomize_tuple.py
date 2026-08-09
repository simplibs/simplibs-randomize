import pytest
from simplibs.randomize.randomizers.type_aware.collections.randomize_tuple import randomize_tuple
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def dummy_tuple_item_gen():
    return "tuple_item"


def test_randomize_tuple_success_parameterized():
    """Verifies successful tuple generation with parameterized type hints and length bounds."""

    class CustomTupleItem:
        pass

    try:
        RANDOMIZERS[CustomTupleItem] = dummy_tuple_item_gen

        # Generate tuple matching tuple[CustomTupleItem, ...]
        result = randomize_tuple(tuple[CustomTupleItem, ...], min_length=2, max_length=2)

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result == ("tuple_item", "tuple_item")

    finally:
        if CustomTupleItem in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomTupleItem]


def test_randomize_tuple_default_fallback():
    """Verifies that passing bare tuple defaults to tuple[str, ...]."""
    result = randomize_tuple(tuple, min_length=1, max_length=2)
    assert isinstance(result, tuple)
    assert 1 <= len(result) <= 2
    for item in result:
        assert isinstance(item, str)


def test_randomize_tuple_zero_length():
    """Verifies that zero length bounds produce an empty tuple."""
    result = randomize_tuple(tuple[int, ...], min_length=0, max_length=0)
    assert isinstance(result, tuple)
    assert len(result) == 0


def test_randomize_tuple_invalid_type_origin_raises_error():
    """Verifies that non-tuple type hints raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_tuple(list[int])  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_tuple_invalid_length_bounds_raises_error():
    """Verifies that invalid length constraints raise unified RandomizeError."""
    # min_length greater than max_length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_tuple(tuple[str, ...], min_length=5, max_length=2)

    assert isinstance(exc_info.value, RandomizeError)

    # negative length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_tuple(tuple[str, ...], min_length=-1, max_length=3)

    assert isinstance(exc_info.value, RandomizeError)