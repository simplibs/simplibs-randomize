from typing import Any, NoReturn
# Outers
from .....exceptions import RandomizeError


def raise_key_not_found(
    key: Any,
) -> NoReturn:
    """Raises an exception indicating that the specified key could not be found in the registry."""

    raise RandomizeError(
        error_name="RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR",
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
    )


_DESIGN_NOTES = """
# raise_key_not_found Exception Helper

## Conceptual Overview
- Type: Unconditional Exception Raising Utility.
- Purpose: Generates a clear, descriptive error when a requested key does not exist in any layer of the registry.
- Role in Architecture: Provides informative failure handling for missing keys during operations like `__delitem__` or `__getitem__`.

## Execution Flow & Architecture

1. **Unconditional Raise:** Immediately instantiates and raises a comprehensive `RandomizeError` wrapping a `KeyError`.
2. **Context Enrichment:** Injects troubleshooting suggestions and key inspection tips (`get_keys_overview`) into the error payload.
"""