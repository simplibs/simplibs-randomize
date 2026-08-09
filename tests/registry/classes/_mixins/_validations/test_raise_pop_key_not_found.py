import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_exception_function,
)
# Tested file
from simplibs.randomize.registry.classes._mixins._validations.raise_pop_key_not_found import raise_pop_key_not_found
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# Test for negative path (raises exception directly)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key",
    [
        "missing_override_key",
        float,
        999,
    ],
)
def test_raise_pop_key_not_found(subtests, key) -> None:
    """Test that missing keys during pop operations raise RandomizeError with correct guidance."""

    assert_exception_function(
        subtests,
        raise_pop_key_not_found,

        invalid_params=(key,),
        exception_type=RandomizeError,

        error_name="POP KEY NOT FOUND",
        label="key",
        value=key,
        problem=f"Cannot pop key '{key}' because it was not found in the registry overrides.",
        expected="A registered key present in the registry user overrides.",
        how_to_fix=(
            f"Ensure the key '{key}' exists before calling pop(), or provide a default value.",
            "Example: reg.pop(str, default=None)",
        ),
        context="Validation of registry item removal via pop() in RandomizersRegistry.",
        exception=KeyError,

        verbose=False
    )