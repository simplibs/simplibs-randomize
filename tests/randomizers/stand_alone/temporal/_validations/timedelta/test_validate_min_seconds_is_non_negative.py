import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.timedelta import (
    validate_min_seconds_is_non_negative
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
        1,
        60,
        86400,
    ],
)
def test_valid_values(subtests, min_seconds) -> None:
    """Test happy path when min_seconds is non-negative."""

    assert_function_valid_input(
        subtests,
        validate_min_seconds_is_non_negative,
        valid_params=(min_seconds,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_seconds",
    [
        -1,
        -60,
        -86400,
    ],
)
def test_invalid_values(subtests, min_seconds) -> None:
    """Test that negative min_seconds raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_min_seconds_is_non_negative,

        invalid_params=(min_seconds,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="min_seconds",
        value=min_seconds,
        problem=f"The min_seconds value {min_seconds} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a min_seconds value that is 0 or greater.",
        ),
        context="Validation of 'min_seconds' parameter bounds in randomize_timedelta().",
        exception=ValueError,

        verbose=False
    )