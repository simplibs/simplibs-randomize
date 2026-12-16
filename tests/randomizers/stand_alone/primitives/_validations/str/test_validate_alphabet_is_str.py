import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.str import (
    validate_alphabet_is_str
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        "abc",
        "",
        "12345",
        " ",
    ],
)
def test_valid_value(subtests: Any, valid_value: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_alphabet_is_str,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        123,       # int
        ['a', 'b'], # list
        None,      # NoneType
        True,      # bool
    ],
)
def test_invalid_value(subtests: Any, invalid_value: Any) -> None:
    assert_exception_function(
        subtests,
        validate_alphabet_is_str,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="alphabet",
        value=invalid_value,
        problem=f"Expected a str, but received {type(invalid_value).__name__}.",
        expected="A non-empty string containing characters to sample from.",
        how_to_fix=(
            "Ensure you pass a string for alphabet.",
            "Example: randomize_str(alphabet='abc123')",
        ),
        context="Validation of 'alphabet' parameter type in randomize_str().",
        exception=TypeError,

        verbose=False
    )