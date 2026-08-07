from typing import Any, Callable
# Outers
from ...bulk_processor import extract_type_and_kwargs


def _process_methods(
    item: Any,
    method: Callable[..., Any],
    pass_kwargs: bool,
) -> Any:
    """Extracts parameters from a bulk item specification and invokes the target method.

    Args:
        item: Input specification item (standalone type hint or a (value_type, kwargs) 2-tuple).
        method: Bound method or callable to execute for each normalized type specification.
        pass_kwargs: Flag indicating whether extracted keyword arguments should be unpacked (**kwargs)
            into the target method.

    Returns:
        Result of invoking the specified method on the extracted type specification.
    """

    # 1. Extract type hint and keyword argument mapping
    val_type, kwargs = extract_type_and_kwargs(item)

    # 2. Invoke method with or without unpacked keyword arguments
    return (
        method(val_type, **kwargs)
        if pass_kwargs
        else method(val_type)
    )


_DESIGN_NOTES = """
# _process_methods Helper Function

## Conceptual Overview
- Type: Single-Item Method Invocation Dispatcher.
- Purpose: Normalizes a bulk input specification item and dispatches it to a bound instance method on `LocalRandomizers`.
- Role in Architecture: Functions as the local equivalent of the global `process_item` helper, adaptively 
  passing kwargs depending on the bound operation.

## Design Rationale & Execution Modes
- **Reuse of Parameter Extraction:** Leverages `extract_type_and_kwargs` from the `bulk_processor` tool package, 
  maintaining full syntax compatibility (supporting standalone types, standard dicts, and `Kwargs` wrappers).
- **Kwargs Pass-Through Control (`pass_kwargs`):**
  - When `pass_kwargs=True` (e.g., executing `randomize` / `get_random_value`), extracted kwargs are unpacked into the method (`method(val_type, **kwargs)`).
  - When `pass_kwargs=False` (e.g., resolving generator callables via `get_randomizer`), keyword arguments are stripped since lookup methods only accept the type target (`method(val_type)`).
"""