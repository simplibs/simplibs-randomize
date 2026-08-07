import pytest
from enum import Enum
from typing import Optional, Iterable
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.enum import (
    validate_exclude_not_all_members
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Define test enums
class Color(Enum):
    RED = 1
    BLUE = 2
    GREEN = 3


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type, exclude",
    [
        (Color, None),
        (Color, []),
        (Color, [Color.RED]),
        (Color, [Color.RED, Color.BLUE]),
    ],
)
def test_valid_values(subtests, enum_type, exclude) -> None:
    """Test happy path when not all enum members are excluded or exclude is None."""

    assert_function_valid_input(
        subtests,
        validate_exclude_not_all_members,
        valid_params=(enum_type, exclude),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type, exclude, expected_value",
    [
        (Color, [Color.RED, Color.BLUE, Color.GREEN], [Color.BLUE, Color.GREEN, Color.RED]),
        (Color, {Color.RED, Color.BLUE, Color.GREEN}, [Color.BLUE, Color.GREEN, Color.RED]),
    ],
)
def test_invalid_values(subtests, enum_type, exclude, expected_value) -> None:
    """Test that excluding all enum members raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_exclude_not_all_members,

        invalid_params=(enum_type, exclude),
        exception_type=RandomizeError,

        error_name="NO AVAILABLE MEMBERS",
        label="exclude",
        value=expected_value,
        problem="All Enum members are excluded; no candidates remain.",
        expected="At least one Enum member must remain available.",
        how_to_fix=(
            "Remove at least one member from the exclude list.",
        ),
        context="Validation of exclude coverage in randomize_enum().",
        exception=ValueError,

        verbose=False
    )