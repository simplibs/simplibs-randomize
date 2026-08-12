import pytest
from simplibs.randomize.randomizers.meta_types.randomize_any import randomize_any
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_any_success_with_choices():
    """Verifies successful random generation from provided candidate types."""
    # int and str are registered by default in RANDOMIZERS
    result = randomize_any(int, str)
    assert isinstance(result, (int, str))


def test_randomize_any_default_fallback():
    """Verifies that empty choices default to generating a string value."""
    result = randomize_any()
    assert isinstance(result, str)


def test_randomize_any_invalid_choice_raises_error():
    """Verifies that unregistered choices raise unified RandomizeError during context validation."""

    class FakeUnregisteredType:
        pass

    with pytest.raises(RandomizeError) as exc_info:
        randomize_any(FakeUnregisteredType)

    assert isinstance(exc_info.value, RandomizeError)