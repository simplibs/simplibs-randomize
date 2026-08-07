import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.timedelta import (
    validate_max_seconds_is_int
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_seconds",
    [
        0,
        60,
        3600,
        86400,
    ],
)
def test_valid_values(subtests, max_seconds) -> None:
    """Test happy path when max_seconds is an integer."""

    assert_function_valid_input(
        subtests,
        validate_max_seconds_is_int,
        valid_params=(max_seconds,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_seconds",
    [
        86400.0,
        "86400",
        None,
        True,
        [86400],
    ],
)
def test_invalid_values(subtests, max_seconds) -> None:
    """Test that non-integer max_seconds raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_max_seconds_is_int,

        invalid_params=(max_seconds,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="max_seconds",
        value=max_seconds,
        problem=f"Expected an int, but received {type(max_seconds).__name__}.",
        expected="A non-negative integer representing maximum seconds.",
        how_to_fix=(
            "Ensure you pass an integer value for max_seconds.",
            "Example: randomize_timedelta(max_seconds=86400)",
        ),
        context="Validation of 'max_seconds' parameter type in randomize_timedelta().",
        exception=TypeError,

        verbose=False
    )