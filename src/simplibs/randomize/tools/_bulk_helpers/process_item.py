from typing import Any
# Inners
from ._extract_type_and_kwargs import _extract_type_and_kwargs


def process_item(
    item: Any,
    *,
    get_randomizers: bool = False,
) -> Any:
    """Processes a single bulk specification item, returning either a randomizer callable or a generated value.

    Args:
        item: Input item specification (either a target value_type hint or a (value_type, kwargs) 2-tuple).
        get_randomizers: Flag indicating whether to return resolved generator callables
            instead of executing value randomization.

    Returns:
        Resolved randomizer callable if get_randomizers is True; otherwise the generated random value.
    """
    from ...get_randomizer import get_randomizer
    from ...randomize import randomize

    # 1. Normalize item into value_type and keyword arguments mapping
    value_type, kwargs = _extract_type_and_kwargs(item)

    # 2. Return either resolved randomizer callable or execute randomized generation
    return (
        get_randomizer(value_type)
        if get_randomizers
        else randomize(value_type, **kwargs)
    )


_DESIGN_NOTES = """
# process_item Helper Function

## Conceptual Overview
- Type: Single-Item Processing Dispatcher.
- Purpose: Bridges bulk processing requests to the underlying resolution (`get_randomizer`) 
  and execution (`randomize`) engines.
- Role in Architecture: Core iteration unit invoked internally by `bulk_randomizer` when processing 
  positional tuples or key-value mapping items.

## Workflow & Execution Dispatch
1. **Extraction:** Calls `_extract_type_and_kwargs(item)` to cleanly split the input specification into 
   `value_type` and `kwargs` mapping (supporting both standalone types and 2-tuples with dicts/Kwargs).
2. **Branching Dispatch:**
   - **`get_randomizers=True` Mode:** Bypasses value generation and delegates directly to `get_randomizer(value_type)`. 
     Returns the raw generator callable or `None`. Note that `kwargs` are omitted in this mode since no function call occurs.
   - **Value Generation Mode (`get_randomizers=False`):** Delegates directly to `randomize(value_type, **kwargs)`, 
     executing dynamic parameter injection and returning the generated random value.

## Lazy Import
- `get_randomizer` and `randomize` are imported inside the function: both import `tools`, so top-level imports from `tools` would be circular.
"""