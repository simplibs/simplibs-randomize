import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.time import (
    validate_min_hour_le_max_hour
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_val, max_val",
    [
        (8, 16),
        (0, 0),
        (10, 23),
    ],
)
def test_valid_values(subtests, min_val, max_val) -> None:
    """Test happy path when min_hour is less than or equal to max_hour."""

    assert_function_valid_input(
        subtests,
        validate_min_hour_le_max_hour,
        valid_params=(min_val, max_val),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "min_val, max_val",
    [
        (17, 8),
        (23, 0),
        (12, 11),
    ],
)
def test_invalid_values(subtests, min_val, max_val) -> None:
    """Test that min_hour greater than max_hour raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_min_hour_le_max_hour,

        invalid_params=(min_val, max_val),
        exception_type=RandomizeError,

        error_name="INVALID RANGE",
        label="min_hour vs max_hour",
        value=(min_val, max_val),
        problem=f"min_hour ({min_val}) is greater than max_hour ({max_val}).",
        expected="min_hour must be less than or equal to max_hour.",
        how_to_fix=(
            "Ensure min_hour <= max_hour.",
            "Example: randomize_time(min_hour=8, max_hour=16)",
        ),
        context="Validation of hour boundaries in randomize_time().",
        exception=ValueError,

        verbose=False
    )