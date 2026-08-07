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
    validate_exclude_members_belong_to_enum
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Define test enums
class Color(Enum):
    RED = 1
    BLUE = 2


class Size(Enum):
    SMALL = 1
    LARGE = 2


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
    """Test happy path when exclude members belong to enum_type or are None."""

    assert_function_valid_input(
        subtests,
        validate_exclude_members_belong_to_enum,
        valid_params=(enum_type, exclude),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "enum_type, exclude, invalid_item",
    [
        (Color, [Size.SMALL], Size.SMALL),
        (Color, [Color.RED, Size.LARGE], Size.LARGE),
        (Color, ["RED"], "RED"),
    ],
)
def test_invalid_values(subtests, enum_type, exclude, invalid_item) -> None:
    """Test that exclude members not belonging to enum_type raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_exclude_members_belong_to_enum,

        invalid_params=(enum_type, exclude),
        exception_type=RandomizeError,

        error_name="INVALID ENUM MEMBER",
        label="exclude",
        value=invalid_item,
        problem="The exclude list contains a value not belonging to enum_type.",
        expected="Only members of the provided Enum.",
        how_to_fix=(
            "Ensure all excluded values belong to the same Enum.",
            "Example: randomize_enum(Color, exclude=[Color.RED])",
        ),
        context="Validation of exclude membership in randomize_enum().",
        exception=ValueError,

        verbose=False
    )