import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.int import (
    validate_max_value_is_int
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        0,
        100,
        -50,
        10000,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid integer max_value values."""

    assert_function_valid_input(
        subtests,
        validate_max_value_is_int,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        1000.0,  # float
        "1000",  # str
        None,    # NoneType
        True,    # bool
        [1000],  # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-integer max_value values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_max_value_is_int,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="max_value",
        value=invalid_value,
        problem=f"Expected an int, but received {type(invalid_value).__name__}.",
        expected="An integer value for max_value.",
        how_to_fix=(
            "Ensure you pass an integer for max_value.",
            "Example: randomize_int(max_value=1000)",
        ),
        context="Validation of 'max_value' parameter type in randomize_int().",
        exception=TypeError,

        verbose=False
    )