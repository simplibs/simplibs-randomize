from typing import Any
# Inners
from ._helpers import process_item


def bulk_randomizer(
    *items: Any,
    get_randomizers: bool = False,
) -> Any:
    """Bulk generates random values or retrieves randomizer callables for multiple type specifications.

    Args:
        *items: One or more target specifications. Each item can be either a target data type hint,
            or a 2-tuple of `(value_type, kwargs_mapping)`. If a single dictionary argument is provided,
            the result is returned as a dictionary preserving the original keys (with dictionary values
            formatted as type hints or 2-tuples).
        get_randomizers: Flag determining whether to return resolved generator callables (Callable)
            instead of executing value randomization.

    Returns:
        A tuple of generated values/randomizers (for positional arguments),
        or a dictionary mapping (if a single dictionary was passed as input).
    """
    # 1. Detect dictionary input variant (single argument that is a dict)
    if len(items) == 1 and isinstance(items[0], dict):
        return {
            name: process_item(item, get_randomizers=get_randomizers)
            for name, item in items[0].items()
        }

    # 2. Standard positional tuple variant
    return tuple(
        process_item(item, get_randomizers=get_randomizers)
        for item in items
    )


_DESIGN_NOTES = """
# bulk_randomizer Tool Function

## Conceptual Overview
- Type: Bulk Execution & Resolution Utility.
- Purpose: Processes multiple type specifications simultaneously, returning either a structure 
  of generated random values or resolved randomizer generator callables.
- Role in Architecture: Top-level utility function providing batch processing for structured models, 
  dictionaries, and multi-variable parameter sets.

## Input Interfaces & Return Data Structures

1. **Positional Arguments Input (`*items`):**
   - Syntax: `bulk_randomizer(int, str, (float, {"min_value": 0.0}))`
   - Output: Returns a `tuple` of processed results matching the order of positional arguments.

2. **Dictionary Mapping Input (`items[0]` is `dict`):**
   - Syntax: `bulk_randomizer({"age": int, "name": str, "score": (float, {"min_value": 0.0})})`
   - Output: Returns a `dict` preserving the original input keys, with values transformed into generated outputs or randomizers.

## Operational Modes (`get_randomizers` flag)
- **`get_randomizers=False` (Default):** Executes value generation for each item via `randomize(value_type, **kwargs)`.
- **`get_randomizers=True`:** Resolves and returns the generator callables via `get_randomizer(value_type)` without invoking them.
"""