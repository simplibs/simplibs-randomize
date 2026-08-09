import pytest
from simplibs.randomize.randomizers.type_aware.collections.randomize_set import randomize_set
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def dummy_unique_counter():
    # Helper to generate unique values if needed, or constant
    return 100


def test_randomize_set_success_parameterized():
    """Verifies successful set generation with parameterized type hints and unique items."""
    counter = 0

    def dummy_incrementing_gen():
        nonlocal counter
        counter += 1
        return counter

    class CustomSetItem:
        pass

    try:
        RANDOMIZERS[CustomSetItem] = dummy_incrementing_gen

        # Generate set matching set[CustomSetItem] with 3 unique elements
        result = randomize_set(set[CustomSetItem], min_length=3, max_length=3)

        assert isinstance(result, set)
        assert len(result) == 3

    finally:
        if CustomSetItem in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomSetItem]


def test_randomize_set_default_fallback():
    """Verifies that passing bare set defaults to set[str]."""
    result = randomize_set(set, min_length=1, max_length=2)
    assert isinstance(result, set)
    assert 1 <= len(result) <= 2
    for item in result:
        assert isinstance(item, str)


def test_randomize_set_zero_length():
    """Verifies that zero length bounds produce an empty set."""
    result = randomize_set(set[int], min_length=0, max_length=0)
    assert isinstance(result, set)
    assert len(result) == 0


def test_randomize_set_max_attempts_collision_safety():
    """Verifies that reaching max_attempts due to constant generation returns the partial set safely."""

    # Always returning the same value causes collisions, but should return what was gathered without throwing
    def dummy_constant_gen():
        return "same_value"

    class ConstantItem:
        pass

    try:
        RANDOMIZERS[ConstantItem] = dummy_constant_gen

        # Requesting length 3 with constant values will exhaust max_attempts quickly
        result = randomize_set(set[ConstantItem], min_length=3, max_length=3, max_attempts=5)

        assert isinstance(result, set)
        assert len(result) == 1  # Only 1 unique item could be added
        assert result == {"same_value"}

    finally:
        if ConstantItem in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[ConstantItem]


def test_randomize_set_invalid_type_origin_raises_error():
    """Verifies that non-set type hints raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_set(list[int])  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_set_invalid_constraints_raises_error():
    """Verifies that invalid constraints (bounds, attempts) raise unified RandomizeError."""
    # min_length greater than max_length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_set(set[str], min_length=4, max_length=1)

    assert isinstance(exc_info.value, RandomizeError)

    # negative max_attempts
    with pytest.raises(RandomizeError) as exc_info:
        randomize_set(set[str], min_length=1, max_length=3, max_attempts=-5)

    assert isinstance(exc_info.value, RandomizeError)