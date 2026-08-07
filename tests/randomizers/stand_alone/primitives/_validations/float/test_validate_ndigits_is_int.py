import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.float import (
    validate_ndigits_is_int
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
    """Test happy path for valid integer ndigits values."""

    assert_function_valid_input(
        subtests,
        validate_ndigits_is_int,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        2.5,      # float
        "2",      # str
        None,     # NoneType
        True,     # bool
        [2],      # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-integer ndigits values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_ndigits_is_int,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="ndigits",
        value=invalid_value,
        problem=f"Expected an int, but received {type(invalid_value).__name__}.",
        expected="An integer value representing the number of decimal places.",
        how_to_fix=(
            "Ensure ndigits is an integer.",
            "Example: randomize_float(ndigits=2)",
        ),
        context="Validation of 'ndigits' parameter type in randomize_float().",
        exception=TypeError,

        verbose=False
    )