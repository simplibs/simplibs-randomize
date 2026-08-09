import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.registry.classes._mixins._validations.validate_key_is_from_defaults import validate_key_is_from_defaults
# Exception
from simplibs.randomize.exceptions import RandomizeError
# Target container for defaults lookup
from simplibs.randomize.registry.RANDOMIZERS import RANDOMIZERS


# ---------------------------------------------------------
# 1) Test for happy path (Keys not in defaults pass silently)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_key",
    [
        "custom_non_default_key",
        type("CustomType", (), {}),
    ],
)
def test_valid_key(subtests, valid_key) -> None:
    """Test happy path for keys that do not belong to built-in defaults."""

    assert_function_valid_input(
        subtests,
        validate_key_is_from_defaults,
        valid_params=(valid_key,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path (Keys belonging to defaults raise RandomizeError)
# ---------------------------------------------------------

# Pick a real default key if available, otherwise fallback to int
default_keys = list(RANDOMIZERS.get_default_keys())
test_default_key = default_keys[0] if default_keys else int


def test_invalid_default_key(subtests) -> None:
    """Test that trying to target a built-in default key raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_key_is_from_defaults,

        invalid_params=(test_default_key,),
        exception_type=RandomizeError,

        error_name="CANNOT DELETE DEFAULT RANDOMIZER",
        label="key",
        value=test_default_key,
        problem=f"The key '{test_default_key}' belongs to built-in default randomizers and cannot be deleted.",
        expected="A key that exists in user overrides.",
        how_to_fix=(
            f"To change the behavior of '{test_default_key}', register a new custom randomizer override instead of deleting it.",
            f"Example: reg.add({test_default_key}, my_custom_randomizer)",
        ),
        context="Validation of registry item deletion in RandomizersRegistry.",
        exception=KeyError,

        verbose=False
    )