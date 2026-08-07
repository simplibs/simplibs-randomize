import pytest
from enum import Enum
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.enum import (
    validate_enum_type_is_enum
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
    """Test happy path when enum_type is an Enum subclass."""

    assert_function_valid_input(
        subtests,
        validate_enum_type_is_enum,
        valid_params=(enum_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type",
    [
        int,
        str,
        dict,
        list,
    ],
)
def test_invalid_values(subtests, enum_type) -> None:
    """Test that non-Enum class raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_enum_type_is_enum,

        invalid_params=(enum_type,),
        exception_type=RandomizeError,

        error_name="INVALID TARGET TYPE",
        label="enum_type",
        value=enum_type,
        problem="The enum_type is not an Enum subclass.",
        expected="A subclass of Enum.",
        how_to_fix=(
            "Ensure that you pass an Enum class.",
            "Example: randomize_enum(Color)",
        ),
        context="Validation of enum_type Enum inheritance in randomize_enum().",
        exception=TypeError,

        verbose=False
    )