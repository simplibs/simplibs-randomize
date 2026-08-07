import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.path import (
    validate_name_length_is_int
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
        10,
        100,
        0,
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid integer name_length values."""

    assert_function_valid_input(
        subtests,
        validate_name_length_is_int,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        10.5,    # float
        "10",    # str
        None,    # NoneType
        False,   # bool
        [10],    # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-integer name_length values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_name_length_is_int,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="name_length",
        value=invalid_value,
        problem=f"Expected an int, but received {type(invalid_value).__name__}.",
        expected="A positive integer representing filename length.",
        how_to_fix=(
            "Ensure you pass an integer value for name_length.",
            "Example: randomize_path(name_length=10)",
        ),
        context="Validation of 'name_length' parameter type in randomize_path().",
        exception=TypeError,

        verbose=False
    )