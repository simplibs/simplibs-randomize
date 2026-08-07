import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.bool import (
    validate_true_probability_is_float
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        0.0,
        0.5,
        1.0,
        0.75,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid float probability values."""

    assert_function_valid_input(
        subtests,
        validate_true_probability_is_float,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        50,       # int
        "0.5",    # str
        None,     # NoneType
        True,     # bool
        [0.5],    # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-float probability values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_true_probability_is_float,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="true_probability",
        value=invalid_value,
        problem=f"Expected a float, but received {type(invalid_value).__name__}.",
        expected="A float value between 0.0 and 1.0 (e.g., 0.5 or 0.8).",
        how_to_fix=(
            "Ensure you pass a floating-point number for the probability constraint.",
            "Example: randomize_bool(true_probability=0.75)",
        ),
        context="Validation of 'true_probability' parameter type in randomize_bool().",
        exception=TypeError,

        verbose=False
    )