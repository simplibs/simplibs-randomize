# Inners
from .bulk_processor import bulk_randomizer
from .decorator import value_type_name
from .local_randomizers import LocalRandomizers


__all__ = [
    "LocalRandomizers",
    "bulk_randomizer",
    "value_type_name",
]


_DESIGN_NOTES = """
# Tools Master Package

## Purpose
Consolidates higher-level auxiliary tools, localized registries, decorators, and internal validation 
logic for the randomizer subsystem into a unified toolset.

## Package Architecture & Components

| Component / Subpackage       | Type                | Description                                                                                     |
| :--------------------------- | :------------------ | :---------------------------------------------------------------------------------------------- |
| **`bulk_randomizer`**        | Utility Function    | Enables batch randomization and lookup for positional and mapping-based type specifications.      |
| **`value_type_name`**        | Decorator           | Marks target function parameters to automatically receive target type metadata during resolution.|
| **`LocalRandomizers`**       | Registry Class      | Contextual dictionary registry allowing isolated rule overrides with global fallbacks.          |
| **`_randomize_validations`** | Internal Helpers    | Encapsulates raise helper routines used by the core `randomize()` function in the package root. |
"""