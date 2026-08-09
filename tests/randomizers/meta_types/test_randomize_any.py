import pytest
from simplibs.randomize.randomizers.meta_types.randomize_any import randomize_any
from simplibs.randomize.registry import RANDOMIZERS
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


def test_randomize_any_validation_disabled():
    """Verifies that validate=False allows using unregistered or custom local types/objects."""

    class UnregisteredCustomType:
        pass

    # Register temporarily or supply a custom factory via local mocking if needed,
    # but here we can just pass an unregistered type with validate=False
    # (assuming get_randomizer handles it or raises a fallback, let's test safe handling)
    def dummy_custom_gen():
        return "custom_val"

    try:
        RANDOMIZERS[UnregisteredCustomType] = dummy_custom_gen

        # With validate=False, it skips checking against registry strict validation rules
        result = randomize_any(UnregisteredCustomType, validate=False)
        assert result == "custom_val"

    finally:
        if UnregisteredCustomType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[UnregisteredCustomType]


def test_randomize_any_invalid_choice_raises_error():
    """Verifies that unregistered choices raise unified RandomizeError when validate=True."""

    class FakeUnregisteredType:
        pass

    with pytest.raises(RandomizeError) as exc_info:
        randomize_any(FakeUnregisteredType, validate=True)

    assert isinstance(exc_info.value, RandomizeError)