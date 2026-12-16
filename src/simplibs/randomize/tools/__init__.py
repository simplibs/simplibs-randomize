# Inners
from .decorator import value_type_name
from .unwrap_annotated import unwrap_annotated
from ._bulk_helpers import process_item
from ._randomize_validations import (
    raise_randomizer_not_found,
    raise_randomizer_execution_failed
)


_DESIGN_NOTES = """
# Tools Master Package

## Purpose
Consolidates higher-level auxiliary tools, localized decorators, bulk processing components, 
and internal exception/validation helpers for the randomizer subsystem into a unified toolset.

## Package Architecture & Components

| Component / Subpackage                  | Type                | Description                                                                                         |
| :-------------------------------------- | :------------------ | :-------------------------------------------------------------------------------------------------- |
| **`value_type_name`**                   | Decorator           | Marks a function parameter to automatically receive target type hint metadata during `randomize()`. |
| **`unwrap_annotated`**                  | Helper              | Strips `Annotated[T, ...]` to `T` before the registry lookup and the type injection.                |
| **`process_item`**                      | Internal Helper     | Dispatches single items to `get_randomizer` or `randomize` based on the execution mode flag.        |
| **`raise_randomizer_not_found`**        | Validate Function   | Signals unresolvable target types or annotations during registry lookup.                            |
| **`raise_randomizer_execution_failed`** | Validate Function   | Wraps runtime exceptions into a structured `RandomizeError` during generation.                      |

"""