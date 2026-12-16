from typing import Any
import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.decimal import (
    validate_exponent_is_non_positive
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
        -1,
        -2,
        -10,
        -100,
    ],
)
def test_valid_value(subtests: Any, valid_value: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_exponent_is_non_positive,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        1,
        2,
        10,
    ],
)
def test_invalid_value(subtests: Any, invalid_value: Any) -> None:
    assert_exception_function(
        subtests,
        validate_exponent_is_non_positive,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="exponent",
        value=invalid_value,
        problem=f"The exponent value {invalid_value} cannot be positive.",
        expected="An integer less than or equal to 0 (e.g., -2 for 0.01).",
        how_to_fix=(
            "Provide a non-positive integer for exponent (e.g., -2, -4, 0).",
        ),
        context="Validation of 'exponent' boundaries in randomize_decimal().",
        exception=ValueError,

        verbose=False
    )