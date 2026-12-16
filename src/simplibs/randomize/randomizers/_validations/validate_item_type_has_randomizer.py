from typing import Any
# Outers
from ...tools import raise_randomizer_not_found


def validate_item_type_has_randomizer(
    item_type: Any,
) -> None:
    """Validates that a randomizer can be resolved for item_type."""
    from ...get_randomizer import get_randomizer

    if get_randomizer(item_type) is not None:
        return

    raise_randomizer_not_found(item_type)


_DESIGN_NOTES = """
# validate_item_type_has_randomizer Validation Helper

## Conceptual Overview
- Type: Conditional Randomizer Resolution Validation Utility.
- Purpose: Enforces that an inner type (list item, dict key or value, tuple element, union variant, `Any` choice)
  can be resolved to a randomizer before any value is generated.
- Role in Architecture: Makes unknown inner types fail the same way on every call, not only when
  the unknown variant happens to be drawn or when the generated length happens to be above zero.

## Execution Flow & Architecture

1. **Resolution:** Calls `get_randomizer(item_type)`, which consults the active registry (global or local) and does not
   raise for an unknown type. Returns silently when a randomizer is found.
2. **Structured Raising:** When nothing is found, delegates to `raise_randomizer_not_found`, so the error is
   identical to the one `randomize()` raises for an unknown top-level type.

## Design & Implementation Details
- `get_randomizer` is imported inside the function: the registry imports the randomizers, which import this
  validation, so a top-level import would be circular.
- The resolved randomizer is deliberately discarded. Values are produced by `randomize(item_type)`, which also injects
  the type into type-aware randomizers (see `@value_type_name`); the lookup here is only the early check.
"""
