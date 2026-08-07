import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.timedelta import (
    validate_min_seconds_is_int
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_seconds",
    [
        0,
        60,
        3600,
        86400,
    ],
)
def test_valid_values(subtests, min_seconds) -> None:
    """Test happy path when min_seconds is an integer."""

    assert_function_valid_input(
        subtests,
        validate_min_seconds_is_int,
        valid_params=(min_seconds,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_seconds",
    [
        0.0,
        "0",
        None,
        True,
        [0],
    ],
)
def test_invalid_values(subtests, min_seconds) -> None:
    """Test that non-integer min_seconds raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_min_seconds_is_int,

        invalid_params=(min_seconds,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="min_seconds",
        value=min_seconds,
        problem=f"Expected an int, but received {type(min_seconds).__name__}.",
        expected="A non-negative integer representing minimum seconds.",
        how_to_fix=(
            "Ensure you pass an integer value for min_seconds.",
            "Example: randomize_timedelta(min_seconds=0)",
        ),
        context="Validation of 'min_seconds' parameter type in randomize_timedelta().",
        exception=TypeError,

        verbose=False
    )