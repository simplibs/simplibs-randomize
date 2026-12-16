from typing import Any
import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.temporal._validations.time import (
    validate_min_hour_in_range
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
        12,
        23,
    ],
)
def test_valid_value(subtests: Any, valid_value: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_min_hour_in_range,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        -1,
        24,
        100,
        -10,
    ],
)
def test_invalid_value(subtests: Any, invalid_value: Any) -> None:
    assert_exception_function(
        subtests,
        validate_min_hour_in_range,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="min_hour",
        value=invalid_value,
        problem=f"The min_hour value {invalid_value} is outside the allowed range [0, 23].",
        expected="An integer hour value in the range 0 <= min_hour <= 23.",
        how_to_fix=(
            "Provide an integer between 0 and 23 for min_hour.",
        ),
        context="Validation of 'min_hour' boundaries in randomize_time().",
        exception=ValueError,

        verbose=False
    )