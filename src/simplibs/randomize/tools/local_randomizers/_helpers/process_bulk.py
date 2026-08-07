from typing import Any, Callable
# Outers
from ._process_methods import _process_methods


def process_bulk(
    items: tuple[Any, ...],
    method: Callable[..., Any],
    *,
    pass_kwargs: bool = True,
) -> Any:
    """Internal processor executing bulk operations over a local registry instance.

    Args:
        items: Tuple of positional items passed to the bulk method (can be a tuple of specifications
            or a single-element tuple containing a dictionary mapping).
        method: Bound method on the `LocalRandomizers` instance to execute per item.
        pass_kwargs: Flag determining whether keyword arguments extracted from items should be passed to `method`.

    Returns:
        A tuple of processed outcomes (for positional arguments) or a dictionary mapping
        preserving original input keys.
    """

    # 1. Dictionary variant (single argument that is a dictionary)
    # e.g., {"a": int, "b": (str, {"min_length": 5})}
    if len(items) == 1 and isinstance(items[0], dict):
        return {
            key: _process_methods(item, method, pass_kwargs)
            for key, item in items[0].items()
        }

    # 2. Standard positional tuple variant
    # e.g., (int, str, (float, {"min_val": 0}))
    return tuple(
        _process_methods(item, method, pass_kwargs)
        for item in items
    )


_DESIGN_NOTES = """
# process_bulk Helper Function

## Conceptual Overview
- Type: Local Bulk Iteration & Processing Dispatcher.
- Purpose: Processes multiple type specifications for `LocalRandomizers` bulk methods 
  (`bulk_randomize`, `bulk_get_random_value`, `bulk_get_randomizers`).
- Role in Architecture: Bridges high-level bulk method calls on `LocalRandomizers` instances to bound 
  instance resolution methods.

## Dual Input Structure Support
1. **Dictionary Format:** Detects `len(items) == 1` with a `dict` payload, reconstructing a output 
   dictionary that preserves original keys while replacing values with processed outcomes.
2. **Positional Tuple Format:** Maps positional arguments into an output tuple of processed results, 
   maintaining index-for-index ordering.
"""