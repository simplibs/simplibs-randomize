import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.registry.classes._mixins._validations.validate_key_is_none import validate_key_is_none
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path (Non-None keys pass silently)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_key",
    [
        int,
        "string_key",
        123,
        type("CustomType", (), {}),
    ],
)
def test_valid_key(subtests: Any, valid_key: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_key_is_none,
        valid_params=(valid_key,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path (None key raises RandomizeError)
# ---------------------------------------------------------

def test_invalid_none_key(subtests: Any) -> None:
    assert_exception_function(
        subtests,
        validate_key_is_none,

        invalid_params=(None,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_REGISTRY_INVALID_KEY_ERROR",
        label="key",
        value=None,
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