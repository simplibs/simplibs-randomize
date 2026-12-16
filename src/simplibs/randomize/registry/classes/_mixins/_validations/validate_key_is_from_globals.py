from typing import Any
# Outers
from .....exceptions import RandomizeError


def validate_key_is_from_globals(
    key: Any,
) -> None:
    """Raises an exception indicating that the key belongs to the global registry layer and cannot be deleted locally."""
    from ....RANDOMIZERS import RANDOMIZERS

    if key in RANDOMIZERS.get_users_keys():

        raise RandomizeError(
            error_name="RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR",
            label="key",
            value=key,
            problem=f"The key '{key}' belongs to the global registry overrides and cannot be deleted from a local registry.",
            expected="A key that exists in local user overrides.",
            how_to_fix=(
                f"To modify or remove the global behavior for '{key}', ",
                f"modify the global registry directly using `remove_randomizer({key})`.",
                f"Example: remove_randomizer({key})",
            ),
            context="Validation of registry item deletion in LocalRegistry.",
            exception=KeyError,
        )


_DESIGN_NOTES = """
# validate_key_is_from_global Exception Helper

## Conceptual Overview
- Type: Conditional Validation Utility.
- Purpose: Enforces that global user overrides accessed via the fallback chain cannot be accidentally removed through a `LocalRegistry` deletion operation (`__delitem__`).
- Role in Architecture: Guards local deletion pipelines against crossing scope boundaries into the global singleton layer.

## Execution Flow & Architecture

1. **Global Presence Check:** Evaluates whether the incoming `key` exists within the global singleton's user keys (`RANDOMIZERS.get_users_keys()`).
2. **Structured Raising:** If found in global overrides, instantiates and raises a comprehensive `RandomizeError` wrapping a `KeyError` with clear instructions on managing global states.

## Lazy Import
- `RANDOMIZERS` is imported inside the function: the singleton is built from the registry classes that use this validation, so a top-level import would be circular.
"""