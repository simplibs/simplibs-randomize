import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.uuid import (
    validate_version_is_int
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        1,
        4,
        5,
        0,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid integer version values."""

    assert_function_valid_input(
        subtests,
        validate_version_is_int,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        4.0,     # float
        "4",     # str
        None,    # NoneType
        False,   # bool
        [4],     # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-integer version values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_version_is_int,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="version",
        value=invalid_value,
        problem=f"Expected an int, but received {type(invalid_value).__name__}.",
        expected="An integer representing the UUID version (e.g., 4).",
        how_to_fix=(
            "Ensure you pass an integer value for version.",
            "Example: randomize_uuid(version=4)",
        ),
        context="Validation of 'version' parameter type in randomize_uuid().",
        exception=TypeError,

        verbose=False
    )