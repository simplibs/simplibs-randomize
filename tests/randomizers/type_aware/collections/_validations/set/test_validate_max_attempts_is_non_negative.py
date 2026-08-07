import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.set import (
    validate_max_attempts_is_non_negative
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_attempts",
    [
        0,
        1,
        50,
        1000,
    ],
)
def test_valid_values(subtests, max_attempts) -> None:
    """Test happy path when max_attempts is non-negative."""

    assert_function_valid_input(
        subtests,
        validate_max_attempts_is_non_negative,
        valid_params=(max_attempts,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "max_attempts",
    [
        -1,
        -10,
        -50,
    ],
)
def test_invalid_values(subtests, max_attempts) -> None:
    """Test that negative max_attempts raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_max_attempts_is_non_negative,

        invalid_params=(max_attempts,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="max_attempts",
        value=max_attempts,
        problem=f"The max_attempts value {max_attempts} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_attempts value that is 0 or greater.",
        ),
        context="Validation of 'max_attempts' parameter bounds in randomize_set().",
        exception=ValueError,

        verbose=False
    )