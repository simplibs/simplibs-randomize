import pytest
from simplibs.randomize.randomizers.type_aware.collections.randomize_list import randomize_list
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def dummy_item_gen():
    return 42


def test_randomize_list_success_parameterized():
    """Verifies successful list generation with parameterized type hints and length bounds."""

    class CustomItem:
        pass

    try:
        RANDOMIZERS[CustomItem] = dummy_item_gen

        # Generate list matching list[CustomItem]
        result = randomize_list(list[CustomItem], min_length=3, max_length=3)

        assert isinstance(result, list)
        assert len(result) == 3
        assert result == [42, 42, 42]

    finally:
        if CustomItem in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomItem]


def test_randomize_list_default_fallback():
    """Verifies that passing bare list defaults to list[str]."""
    result = randomize_list(list, min_length=1, max_length=2)
    assert isinstance(result, list)
    assert 1 <= len(result) <= 2
    for item in result:
        assert isinstance(item, str)


def test_randomize_list_zero_length():
    """Verifies that zero length bounds produce an empty list."""
    result = randomize_list(list[int], min_length=0, max_length=0)
    assert isinstance(result, list)
    assert len(result) == 0


def test_randomize_list_invalid_type_origin_raises_error():
    """Verifies that non-list type hints raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_list(dict[str, int])  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_list_invalid_length_bounds_raises_error():
    """Verifies that invalid length constraints raise unified RandomizeError."""
    # min_length greater than max_length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_list(list[str], min_length=4, max_length=1)

    assert isinstance(exc_info.value, RandomizeError)

    # negative length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_list(list[str], min_length=-2, max_length=3)

    assert isinstance(exc_info.value, RandomizeError)