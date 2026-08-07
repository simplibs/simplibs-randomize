import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import assert_exception_function
# Tested file
from simplibs.randomize.dictionaries.base_class._validations import (
    raise_subclass_key_is_not_a_type
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Helper instance/value for testing
class DummyClass:
    pass

dummy_instance = DummyClass()


# ---------------------------------------------------------
# Test for exception path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key, key_type_name",
    [
        (dummy_instance, "DummyClass"),
        ("not_a_type", "str"),
        (123, "int"),
    ],
)
def test_raise_subclass_key_is_not_a_type(subtests, key, key_type_name) -> None:
    """Test that passing a non-type key raises RandomizeError with expected attributes."""

    assert_exception_function(
        subtests,
        raise_subclass_key_is_not_a_type,

        invalid_params=(key,),
        exception_type=RandomizeError,

        error_name="INVALID_SUBCLASS_KEY",
        label="key",
        value=key,
        problem=(
            "The registered key for subclass matching is not a type/class object.",
            f"Received an instance of '{key_type_name}' instead of a valid type class.",
        ),
        expected="A valid Python class object (e.g., BaseModel, CustomClass, Enum).",
        context=(
            f"Received key: {key!r}",
            f"Received key type: {key_type_name}",
            "Target registry: SUBCLASSES_RANDOMIZERS",
        ),
        how_to_fix=(
            "Ensure you pass the class itself, not an instance or string label.",
            "Example of correct usage: SUBCLASSES_RANDOMIZERS.add(MyBaseClass, my_generator)",
            "Example of incorrect usage: SUBCLASSES_RANDOMIZERS.add(MyBaseClass(), my_generator)",
        ),
        exception=TypeError,

        verbose=False
    )