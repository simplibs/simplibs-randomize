import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.set import (
    validate_max_attempts_is_int
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_attempts",
    [
        0,
        10,
        50,
        1000,
    ],
)
def test_valid_values(subtests, max_attempts) -> None:
    """Test happy path when max_attempts is an integer."""

    assert_function_valid_input(
        subtests,
        validate_max_attempts_is_int,
        valid_params=(max_attempts,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_attempts",
    [
        50.0,
        "50",
        None,
        True,
        [50],
    ],
)
def test_invalid_values(subtests, max_attempts) -> None:
    """Test that non-integer max_attempts raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_max_attempts_is_int,

        invalid_params=(max_attempts,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="max_attempts",
        value=max_attempts,
        problem=f"Expected an int, but received {type(max_attempts).__name__}.",
        expected="A non-negative integer representing the maximum number of attempts to generate unique items.",
        how_to_fix=(
            "Ensure you pass an integer value for max_attempts.",
            "Example: randomize_set(set[str], max_attempts=50)",
        ),
        context="Validation of 'max_attempts' parameter type in randomize_set().",
        exception=TypeError,

        verbose=False
    )