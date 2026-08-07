import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.dictionaries.base_class._validations import (
    validate_key_is_none
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key",
    [
        int,
        str,
        "some_key",
        123,
    ],
)
def test_valid_values(subtests, key) -> None:
    """Test happy path when key is not None."""

    assert_function_valid_input(
        subtests,
        validate_key_is_none,
        valid_params=(key,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key",
    [
        None,
    ],
)
def test_invalid_values(subtests, key) -> None:
    """Test that passing None as key raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_key_is_none,

        invalid_params=(key,),
        exception_type=RandomizeError,

        error_name="INVALID REGISTRATION KEY",
        label="key",
        value=key,
        problem="The registration key cannot be None.",
        expected="A valid type or object to map a randomizer to (e.g., int, str, CustomClass).",
        how_to_fix=(
            "Ensure you pass a valid non-None type or key when adding a randomizer.",
            "Example: user_randomizers.add(str, my_custom_str_randomizer)",
        ),
        context="Validation of dictionary key registration in RandomizerBase.",
        exception=ValueError,

        verbose=False
    )