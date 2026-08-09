# Inners
from .RegistryBase import RegistryBase
from .RandomizersRegistry import RandomizersRegistry
from .LocalRegistry import LocalRegistry


__all__ = [
    "RegistryBase",
    "RandomizersRegistry",
    "LocalRegistry",
]


_DESIGN_NOTES = """
# Registry Classes Package

## Purpose
Provides concrete registry classes and shared foundational logic for randomizer storage and lookup management.

## Exported Classes

| Component             | Type           | Description                                                                                     |
| :-------------------- | :------------- | :---------------------------------------------------------------------------------------------- |
| `RegistryBase`        | Base Class     | Abstract-like base container managing system-wide default randomizers and context management.   |
| `RandomizersRegistry` | Concrete Class | Global singleton registry implementing user overrides, subclass indexes, and mixing protocols.  |
| `LocalRegistry`       | Concrete Class | Isolated local registry implementing multi-tier fallback chains to the global singleton state.  |
"""