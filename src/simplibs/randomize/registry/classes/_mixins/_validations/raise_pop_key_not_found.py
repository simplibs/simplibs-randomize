from typing import Any, NoReturn
# Outers
from .....exceptions import RandomizeError


def raise_pop_key_not_found(
    key: Any,
) -> NoReturn:
    """Raises an exception indicating that the specified key could not be found during a pop operation."""

    raise RandomizeError(
        error_name="RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR",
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
    )


_DESIGN_NOTES = """
# raise_pop_key_not_found Exception Helper

## Conceptual Overview
- Type: Unconditional Exception Raising Utility.
- Purpose: Wraps standard missing-key failures during `pop()` operations into a rich, user-friendly `RandomizeError`.
- Role in Architecture: Enhances `MappingMethods.pop()` error reporting so that missing keys during explicit popping provide structured guidance instead of a raw traceback.

## Execution Flow & Architecture

1. **Unconditional Raise:** Triggered inside the `except KeyError:` block when `default is UNSET`.
2. **Context Enrichment:** Translates the standard `KeyError` into a structured library error wrapping `KeyError` as its dynamic parent, injecting helpful instructions for safe popping patterns.
"""