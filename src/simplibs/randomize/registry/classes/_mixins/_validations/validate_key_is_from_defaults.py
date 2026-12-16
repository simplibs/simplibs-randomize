from typing import Any
# Outers
from .....exceptions import RandomizeError


def validate_key_is_from_defaults(
    key: Any,
) -> None:
    """Raises an exception indicating that the key belongs to built-in defaults and cannot be deleted."""
    from ....RANDOMIZERS import RANDOMIZERS

    if key in RANDOMIZERS.get_default_keys():

        raise RandomizeError(
            error_name="RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR",
            label="key",
            value=key,
            problem=f"The key '{key}' belongs to built-in default randomizers and cannot be deleted.",
            expected="A key that exists in user overrides.",
            how_to_fix=(
                f"To change the behavior of '{key}', register a new custom randomizer override instead of deleting it.",
                f"Example: reg.add({key}, my_custom_randomizer)",
            ),
            context="Validation of registry item deletion in RandomizersRegistry.",
            exception=KeyError,
        )


_DESIGN_NOTES = """
# validate_key_is_from_defaults Exception Helper

## Conceptual Overview
- Type: Conditional Validation Utility.
- Purpose: Enforces that built-in default randomizers cannot be removed from registries since they are system-wide read-only foundations.
- Role in Architecture: Guards deletion operations (`__delitem__`) against accidental removal of core default mappings.

## Execution Flow & Architecture

1. **Default Check:** Evaluates whether the incoming `key` exists within the registry's default randomizers container.
2. **Structured Raising:** If found in defaults, instantiates and raises a comprehensive `RandomizeError` wrapping a `KeyError` with clear instructions on how to override instead of deleting.

## Lazy Import
- `RANDOMIZERS` is imported inside the function: the singleton is built from the registry classes that use this validation, so a top-level import would be circular.
"""