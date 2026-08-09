import pytest
from simplibs.randomize.randomize import randomize
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def dummy_generator_success(type_hint=None, prefix="val"):
    return f"{prefix}_generated"


def dummy_generator_with_metadata(type_hint=None, target_type=None):
    return f"typed_{target_type.__name__ if hasattr(target_type, '__name__') else str(target_type)}"


def dummy_generator_failing(type_hint=None):
    raise ValueError("Internal generation error")


def test_randomize_none_guard():
    """Verifies randomize returns None immediately when input is None."""
    assert randomize(None) is None


def test_randomize_success_and_kwargs():
    """Verifies successful randomization with custom kwargs passed to the generator."""

    class CustomType:
        pass

    try:
        RANDOMIZERS[CustomType] = dummy_generator_success
        result = randomize(CustomType, prefix="test")
        assert result == "test_generated"
    finally:
        if CustomType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomType]


def test_randomize_not_found_raises_error():
    """Verifies RandomizeError is raised when target type cannot be resolved."""

    class UnregisteredType: pass

    with pytest.raises(RandomizeError) as exc_info:
        randomize(UnregisteredType)

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_metadata_injection():
    """Verifies automatic injection of value_type via _value_type_name attribute metadata."""

    class MetaType:
        pass

    # Simulate decorator setting _value_type_name on callable
    dummy_generator_with_metadata._value_type_name = "target_type"

    try:
        RANDOMIZERS[MetaType] = dummy_generator_with_metadata
        result = randomize(MetaType)
        assert result == "typed_MetaType"

        # Verify explicit kwargs take precedence over automatic injection
        result_explicit = randomize(MetaType, target_type=str)
        assert result_explicit == "typed_str"
    finally:
        if hasattr(dummy_generator_with_metadata, "_value_type_name"):
            delattr(dummy_generator_with_metadata, "_value_type_name")
        if MetaType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[MetaType]


def test_randomize_execution_failure_wraps_exception():
    """Verifies that runtime exceptions during generation are caught and wrapped into unified RandomizeError
    while preserving native exception ancestry (like ValueError) via dynamic inheritance.
    """

    class FailingType:
        pass

    try:
        RANDOMIZERS[FailingType] = dummy_generator_failing

        with pytest.raises(RandomizeError) as exc_info:
            randomize(FailingType)

        # Verify dynamic inheritance allows catching via the native exception type as well
        assert isinstance(exc_info.value, ValueError)

    finally:
        if FailingType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[FailingType]