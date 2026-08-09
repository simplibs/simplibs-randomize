import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.registry.classes._mixins._validations.validate_key_is_from_globals import validate_key_is_from_globals
# Exception
from simplibs.randomize.exceptions import RandomizeError
# Target container for globals lookup
from simplibs.randomize.registry.RANDOMIZERS import RANDOMIZERS


# ---------------------------------------------------------
# 1) Test for happy path (Keys not in global overrides pass silently)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_key",
    [
        "pure_local_key",
        type("PureLocalType", (), {}),
    ],
)
def test_valid_key(subtests, valid_key) -> None:
    """Test happy path for keys that do not belong to the global registry overrides."""

    assert_function_valid_input(
        subtests,
        validate_key_is_from_globals,
        valid_params=(valid_key,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path (Keys belonging to globals raise RandomizeError)
# ---------------------------------------------------------

def test_invalid_global_key(subtests) -> None:
    """Test that trying to delete a key belonging to global overrides from a local registry raises RandomizeError."""

    # Temporarily add a key to global users keys to simulate a global override
    test_global_key = type("TempGlobalType", (), {})
    RANDOMIZERS.add(test_global_key, lambda: 1)

    try:
        assert_exception_function(
            subtests,
            validate_key_is_from_globals,

            invalid_params=(test_global_key,),
            exception_type=RandomizeError,

            error_name="CANNOT DELETE GLOBAL RANDOMIZER LOCALLY",
            label="key",
            value=test_global_key,
            problem=f"The key '{test_global_key}' belongs to the global registry overrides and cannot be deleted from a local registry.",
            expected="A key that exists in local user overrides.",
            how_to_fix=(
                f"To modify or remove the global behavior for '{test_global_key}', ",
                f"modify the global registry directly using `remove_randomizer({test_global_key})`.",
                f"Example: remove_randomizer({test_global_key})",
            ),
            context="Validation of registry item deletion in LocalRegistry.",
            exception=KeyError,

            verbose=False
        )
    finally:
        # Clean up global registry afterwards
        if test_global_key in RANDOMIZERS:
            RANDOMIZERS.pop(test_global_key, default=None)