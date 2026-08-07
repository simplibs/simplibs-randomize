import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.path import (
    validate_name_length_is_positive
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        1,
        5,
        10,
        100,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for positive integer name_length values."""

    assert_function_valid_input(
        subtests,
        validate_name_length_is_positive,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        0,
        -1,
        -5,
        -100,
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-positive name_length values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_name_length_is_positive,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="PARAMETER OUT OF BOUNDS",
        label="name_length",
        value=invalid_value,
        problem=f"The name_length value {invalid_value} must be greater than 0.",
        expected="An integer greater than 0.",
        how_to_fix=(
            "Provide a positive integer for name_length (e.g., 5, 10).",
        ),
        context="Validation of 'name_length' boundaries in randomize_path().",
        exception=ValueError,

        verbose=False
    )