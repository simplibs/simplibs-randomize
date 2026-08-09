import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_exception_function,
)
# Tested file
from simplibs.randomize.tools._randomize_validations.raise_randomizer_not_found import raise_randomizer_not_found
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Dummy custom type for testing
class CustomUnregisteredType:
    pass


# ---------------------------------------------------------
# Test for negative path (raises exception directly)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "value_type",
    [
        CustomUnregisteredType,
        str,
    ],
)
def test_raise_randomizer_not_found(subtests, value_type) -> None:
    """Test that missing randomizers raise RandomizeError with correct context and remediation instructions."""

    type_name = getattr(value_type, "__name__", str(value_type))

    assert_exception_function(
        subtests,
        raise_randomizer_not_found,

        invalid_params=(value_type,),
        exception_type=RandomizeError,

        error_name="RANDOMIZER_NOT_FOUND",
        exception=KeyError,
        label="value_type",
        value=value_type,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {value_type!r}",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            f"RANDOMIZERS.add({type_name}, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),

        verbose=False
    )