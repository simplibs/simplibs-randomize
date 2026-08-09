from typing import TYPE_CHECKING
# Outers
from ..RANDOMIZERS import RANDOMIZERS
# Inners
from ._CURRENT_REGISTRY import _CURRENT_REGISTRY
# Annotations
if TYPE_CHECKING:
    from ..classes.RegistryBase import RegistryBase


def get_current_registry() -> "RegistryBase":
    """Returns the currently active randomizer registry.

    Falls back to the global RANDOMIZERS singleton when no registry
    has been activated via a `with` block.
    """
    local_registry = _CURRENT_REGISTRY.get()

    return (
        RANDOMIZERS
        if local_registry is None
        else local_registry
    )


_DESIGN_NOTES = """
# get_current_registry Helper Function

## Conceptual Overview
- Type: Registry Resolution Utility Function.
- Purpose: Resolves and returns the active randomizer registry for the current execution context.
- Role in Architecture: Serves as the central bridge for all randomizer lookups, 
  deciding whether to use an active thread-safe context registry or fall back to the global singleton.

## Purpose & Architecture
- `get_current_registry` checks the `_CURRENT_REGISTRY` context variable. 
- If a custom or local registry has been activated via a `with` statement, it returns that instance. 
- Otherwise, it safely falls back to the default global `RANDOMIZERS` instance.

## Design & Implementation Details
- **Type Safety:** Uses `TYPE_CHECKING` guards for forward referencing `RegistryBase` 
  to avoid circular import issues during runtime initialization.
"""