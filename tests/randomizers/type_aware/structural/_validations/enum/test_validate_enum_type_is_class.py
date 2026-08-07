import pytest
from enum import Enum
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.enum import (
    validate_enum_type_is_class
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Define a sample enum for testing
class SampleEnum(Enum):
    RED = 1


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type",
    [
        SampleEnum,
        Enum,
    ],
)
def test_valid_values(subtests, enum_type) -> None:
    """Test happy path when enum_type is a class."""

    assert_function_valid_input(
        subtests,
        validate_enum_type_is_class,
        valid_params=(enum_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type",
    [
        SampleEnum.RED,
        "SampleEnum",
        123,
        None,
        {},
    ],
)
def test_invalid_values(subtests, enum_type) -> None:
    """Test that non-class enum_type raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_enum_type_is_class,

        invalid_params=(enum_type,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="enum_type",
        value=enum_type,
        problem="The enum_type parameter is not a class.",
        expected="An Enum class.",
        how_to_fix=(
            "Pass an Enum class instead of an instance or other object.",
            "Example: randomize_enum(Color)",
        ),
        context="Validation of enum_type class requirement in randomize_enum().",
        exception=TypeError,

        verbose=False
    )