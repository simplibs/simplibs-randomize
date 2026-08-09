import pytest
from simplibs.randomize.tools.decorator import value_type_name
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_value_type_name_decorator_success():
    """Verifies that the decorator successfully attaches the _value_type_name attribute to a callable."""

    @value_type_name("target_type")
    def dummy_generator(target_type=None, prefix="val"):
        return f"{prefix}_{target_type}"

    # Verify metadata attribute was properly injected
    assert hasattr(dummy_generator, "_value_type_name")
    assert dummy_generator._value_type_name == "target_type"

    # Verify the underlying function execution still works as expected
    result = dummy_generator(target_type="int", prefix="test")
    assert result == "test_int"


def test_value_type_name_invalid_param_name_raises_error():
    """Verifies that passing a non-string parameter name raises the unified RandomizeError."""

    with pytest.raises(RandomizeError) as exc_info:
        @value_type_name(123)  # Invalid non-string param_name
        def dummy_generator(type_hint=None):
            pass

    assert isinstance(exc_info.value, RandomizeError)