import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.float import (
    validate_ndigits_is_non_negative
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
        1,
        2,
        10,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid non-negative ndigits values."""

    assert_function_valid_input(
        subtests,
        validate_ndigits_is_non_negative,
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
        -2,
        -10,
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that negative ndigits values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_ndigits_is_non_negative,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="ndigits",
        value=invalid_value,
        problem=f"The ndigits value {invalid_value} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a non-negative integer for ndigits (e.g., 0, 2, 4).",
        ),
        context="Validation of 'ndigits' boundaries in randomize_float().",
        exception=ValueError,

        verbose=False
    )