import pytest

# Target
from src.simplibs.randomize.exceptions._validations.subclass import (
    raise_subclass_key_is_not_a_type
)

# Exception type
from src.simplibs.randomize.exceptions import RandomizeError

# SimpleException functional testing tool
from simplibs.exception.testing import assert_exception_function


def test_raise_subclass_key_is_not_a_type(subtests):
    """Comprehensive functional audit of the structured RandomizeError."""

    bad_key = 123  # not a class → triggers the error
    key_type_name = type(bad_key).__name__

    assert_exception_function(
        subtests,
        raise_subclass_key_is_not_a_type,
        exception_type=RandomizeError,
        invalid_params=(bad_key,),   # function has exactly one parameter
        # Telemetry fields expected inside the exception:
        error_name="INVALID_SUBCLASS_KEY",
        label="key",
        value=bad_key,
        problem=(
            "The registered key for subclass matching is not a type/class object.",
            f"Received an instance of '{key_type_name}' instead of a valid type class.",
        ),
        expected="A valid Python class object (e.g., BaseModel, CustomClass, Enum).",
        context=(
            f"Received key: {bad_key!r}",
            f"Received key type: {key_type_name}",
            "Target registry: SUBCLASSES_RANDOMIZERS",
        ),
        how_to_fix=(
            "Ensure you pass the class itself, not an instance or string label.",
            "Example of correct usage: SUBCLASSES_RANDOMIZERS.add(MyBaseClass, my_generator)",
            "Example of incorrect usage: SUBCLASSES_RANDOMIZERS.add(MyBaseClass(), my_generator)",
        ),
        verbose=False,   # silent mode (recommended for CI)
        deep_check=True, # full telemetry audit
    )
