from contextvars import ContextVar
from typing import TYPE_CHECKING, Optional
# Annotations
if TYPE_CHECKING:
    from ..classes.RegistryBase import RegistryBase


_CURRENT_REGISTRY: ContextVar[Optional["RegistryBase"]] = ContextVar(
    "_current_registry", default=None
)


_DESIGN_NOTES = """
# _CURRENT_REGISTRY Context Variable

## Conceptual Overview
- Type: `contextvars.ContextVar[RegistryBase | None]`
- Purpose: Maintains thread-safe and async-safe context propagation for active randomizer registries.
- Role in Architecture: Acts as the storage mechanism behind context managers (`with` blocks) 
  for both `RandomizersRegistry` and `LocalRegistry`, allowing nested and concurrent execution 
  scopes to isolate registry lookups.

## Purpose & Architecture
- `_CURRENT_REGISTRY` stores a reference to the currently active registry instance within the execution context. 
- By leveraging `ContextVar`, it guarantees that context switches across threads or async tasks 
  do not bleed registry states into one another.

## Design & Implementation Details
- **Lazy Type Checking:** Imports `RegistryBase` strictly under `TYPE_CHECKING` to prevent 
  circular import dependencies between the registry tools and implementation classes.
- **Default State:** Defaults to `None`, indicating that no custom or local registry is explicitly 
  active in the current scope, prompting a fallback to the global singleton.
"""