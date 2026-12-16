import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.int import (
    validate_min_value_is_int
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
        10,
        -50,
        1000,
    ],
)
def test_valid_value(subtests: Any, valid_value: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_min_value_is_int,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        0.0,     # float
        "0",     # str
        None,    # NoneType
        False,   # bool
        [0],     # list
    ],
)
def test_invalid_value(subtests: Any, invalid_value: Any) -> None:
    assert_exception_function(
        subtests,
        validate_min_value_is_int,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="min_value",
        value=invalid_value,
        problem=f"Expected an int, but received {type(invalid_value).__name__}.",
        expected="An integer value for min_value.",
        how_to_fix=(
            "Ensure you pass an integer for min_value.",
            "Example: randomize_int(min_value=0)",
        ),
        context="Validation of 'min_value' parameter type in randomize_int().",
        exception=TypeError,

        verbose=False
    )