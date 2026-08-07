import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.time import (
    validate_min_hour_is_int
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
        8,
        23,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid integer min_hour values."""

    assert_function_valid_input(
        subtests,
        validate_min_hour_is_int,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        8.0,     # float
        "8",     # str
        None,    # NoneType
        False,   # bool
        [8],     # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-integer min_hour values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_min_hour_is_int,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="min_hour",
        value=invalid_value,
        problem=f"Expected an int, but received {type(invalid_value).__name__}.",
        expected="An integer between 0 and 23.",
        how_to_fix=(
            "Ensure you pass an integer value for min_hour.",
            "Example: randomize_time(min_hour=8)",
        ),
        context="Validation of 'min_hour' parameter type in randomize_time().",
        exception=TypeError,

        verbose=False
    )