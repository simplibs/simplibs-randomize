import pytest

# Target
from src.simplibs.randomize.exceptions._validations.key import (
    validate_key_is_none
)

# Exception type
from src.simplibs.randomize.exceptions import RandomizeError

# SimpleException functional testing tool
from simplibs.exception.testing import assert_exception_function


def test_validate_key_is_none(subtests):
    """Comprehensive functional audit of the structured RandomizeError."""

    bad_key = None

    assert_exception_function(
        subtests,
        validate_key_is_none,
        exception_type=RandomizeError,
        invalid_params=(bad_key,),   # jediný parametr funkce
        # Telemetry fields expected inside the exception:
        error_name="INVALID REGISTRATION KEY",
        label="key",
        value=bad_key,
        problem="The registration key cannot be None.",
        expected="A valid type or object to map a randomizer to (e.g., int, str, CustomClass).",
        how_to_fix=(
            "Ensure you pass a valid non-None type or key when adding a randomizer.",
            "Example: user_randomizers.add(str, my_custom_str_randomizer)",
        ),
        context="Validation of dictionary key registration in RandomizerBase.",
        exception=ValueError,
        verbose=False,
        deep_check=True,
    )
