import pytest
from enum import Enum
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.enum import (
    validate_enum_type_has_members
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Define test enums
class ValidEnum(Enum):
    RED = 1
    BLUE = 2


class EmptyEnum(Enum):
    pass


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type",
    [
        ValidEnum,
    ],
)
def test_valid_values(subtests, enum_type) -> None:
    """Test happy path when enum_type defines at least one member."""

    assert_function_valid_input(
        subtests,
        validate_enum_type_has_members,
        valid_params=(enum_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type",
    [
        EmptyEnum,
    ],
)
def test_invalid_values(subtests, enum_type) -> None:
    """Test that empty enum_type raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_enum_type_has_members,

        invalid_params=(enum_type,),
        exception_type=RandomizeError,

        error_name="EMPTY ENUM",
        label="enum_type",
        value=enum_type,
        problem="The enum_type does not define any members.",
        expected="An Enum with at least one member.",
        how_to_fix=(
            "Add at least one member to the Enum.",
            "Example:",
            "    class Color(Enum):",
            "        RED = 1",
        ),
        context="Validation of enum_type member count in randomize_enum().",
        exception=ValueError,

        verbose=False
    )