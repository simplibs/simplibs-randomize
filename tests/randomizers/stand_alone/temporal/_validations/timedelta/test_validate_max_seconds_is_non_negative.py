import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.timedelta import (
    validate_max_seconds_is_non_negative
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
        1,
        60,
        86400,
    ],
)
def test_valid_values(subtests, max_seconds) -> None:
    """Test happy path when max_seconds is non-negative."""

    assert_function_valid_input(
        subtests,
        validate_max_seconds_is_non_negative,
        valid_params=(max_seconds,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_seconds",
    [
        -1,
        -60,
        -86400,
    ],
)
def test_invalid_values(subtests, max_seconds) -> None:
    """Test that negative max_seconds raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_max_seconds_is_non_negative,

        invalid_params=(max_seconds,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="max_seconds",
        value=max_seconds,
        problem=f"The max_seconds value {max_seconds} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_seconds value that is 0 or greater.",
        ),
        context="Validation of 'max_seconds' parameter bounds in randomize_timedelta().",
        exception=ValueError,

        verbose=False
    )