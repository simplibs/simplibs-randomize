import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_exception_function,
)
# Tested file
from simplibs.randomize.registry.classes._mixins._validations.raise_key_not_found import raise_key_not_found
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# Test for negative path (raises exception directly)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key",
    [
        "non_existent_key",
        int,
        123,
    ],
)
def test_raise_key_not_found(subtests, key) -> None:
    """Test that missing keys raise RandomizeError with correct registry context and remediation advice."""

    assert_exception_function(
        subtests,
        raise_key_not_found,

        invalid_params=(key,),
        exception_type=RandomizeError,

        error_name="REGISTRY KEY NOT FOUND",
        label="key",
        value=key,
        problem=f"The key '{key}' was not found in the registry overrides or defaults.",
        expected="A registered data type or lookup key present in the registry.",
        how_to_fix=(
            f"Ensure the key '{key}' is correctly spelled and has been previously registered.",
            "Inspect available keys using `reg.get_keys_overview()` or add the key via `reg.add(...)`.",
        ),
        context="Validation of registry item lookup and deletion in RandomizersRegistry.",
        exception=KeyError,

        verbose=False
    )