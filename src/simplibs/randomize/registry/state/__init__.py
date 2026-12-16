# Inners
from .CURRENT_REGISTRY import CURRENT_REGISTRY
from .get_current_registry import get_current_registry


_DESIGN_NOTES = """
# Registry Tools Sub-Package

## Purpose
Provides internal thread-safe context management utilities for tracking and resolving the currently active registry instance.

## Exported Functions & Components

| Component             | Description                                                                                     |
| :-------------------- | :---------------------------------------------------------------------------------------------- |
| `CURRENT_REGISTRY`   | Context variable holding the currently active registry instance for the current execution thread.|
| `get_current_registry`| Retrieves the active registry from context, falling back to the global `RANDOMIZERS` singleton. |
"""