# Inners (Singleton & Aliases)
from .RANDOMIZERS import (
    RANDOMIZERS,
    add_randomizer,
    add_randomizers,
    remove_randomizer,
    remove_randomizers,
    reset_randomizers,
    subclass_search,
)

# Inners (Classes)
from .classes.RegistryBase import RegistryBase
from .classes.RandomizersRegistry import RandomizersRegistry
from .classes.LocalRegistry import LocalRegistry


__all__ = [
    # Singleton & Functional Aliases
    "RANDOMIZERS",
    "add_randomizer",
    "add_randomizers",
    "remove_randomizer",
    "remove_randomizers",
    "reset_randomizers",
    "subclass_search",
    # Classes
    "RegistryBase",
    "RandomizersRegistry",
    "LocalRegistry",
]


_DESIGN_NOTES = """
# Randomize Registry Package

## Purpose
Acts as the public entry point for the registry sub-package, exposing the default global singleton, functional convenience helpers, and concrete registry implementations.

## Exported Components Overview

| Component            | Type              | Description                                                                                     |
| :------------------- | :---------------- | :---------------------------------------------------------------------------------------------- |
| `RANDOMIZERS`        | Singleton Instance| Default global randomizers registry instance.                                                   |
| `add_randomizer`     | Function Alias    | Bounded method alias for adding a single custom randomizer.                                     |
| `add_randomizers`    | Function Alias    | Bounded method alias for adding multiple custom randomizers in bulk.                            |
| `remove_randomizer`  | Function Alias    | Bounded method alias for removing a custom randomizer override.                                 |
| `remove_randomizers` | Function Alias    | Bounded method alias for removing multiple custom randomizer overrides in bulk.                 |
| `reset_randomizers`  | Function Alias    | Bounded method alias for resetting all user overrides.                                          |
| `subclass_search`    | Function Alias    | Bounded method alias for searching registered subclass hierarchies.                             |
| `RegistryBase`       | Base Class        | Abstract-like foundation managing default randomizers and context manager support.              |
| `RandomizersRegistry`| Concrete Class    | Global singleton registry container.                                                            |
| `LocalRegistry`      | Concrete Class    | Isolated local registry container supporting fallback to global singleton layers.               |
"""