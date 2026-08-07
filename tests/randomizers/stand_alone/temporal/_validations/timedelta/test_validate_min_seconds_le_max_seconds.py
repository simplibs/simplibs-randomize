import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.timedelta import (

    validate_min_seconds_le_max_seconds)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_seconds, max_seconds",
    [
        (0, 0),
        (0, 3600),
        (60, 60),
        (3600, 86400),
    ],
)
def test_valid_values(subtests, min_seconds, max_seconds) -> None:
    """Test happy path when min_seconds is less than or equal to max_seconds."""

    assert_function_valid_input(
        subtests,
        validate_min_seconds_le_max_seconds,
        valid_params=(min_seconds, max_seconds),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_seconds, max_seconds",
    [
        (1, 0),
        (3600, 60),
        (86400, 3600),
    ],
)
def test_invalid_values(subtests, min_seconds, max_seconds) -> None:
    """Test that min_seconds greater than max_seconds raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_min_seconds_le_max_seconds,

        invalid_params=(min_seconds, max_seconds),
        exception_type=RandomizeError,

        error_name="INVALID RANGE",
        label="min_seconds vs max_seconds",
        value=(min_seconds, max_seconds),
        problem=f"min_seconds ({min_seconds}) is greater than max_seconds ({max_seconds}).",
        expected="min_seconds must be less than or equal to max_seconds.",
        how_to_fix=(
            "Ensure min_seconds <= max_seconds.",
            "Example: randomize_timedelta(min_seconds=0, max_seconds=3600)",
        ),
        context="Validation of range bounds in randomize_timedelta().",
        exception=ValueError,

        verbose=False
    )