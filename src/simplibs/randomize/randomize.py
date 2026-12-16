from typing import Any
# Inners
from .get_randomizer import get_randomizer
from .tools import (
    raise_randomizer_execution_failed,
    raise_randomizer_not_found,
    unwrap_annotated,
)


def randomize(
    value_type: Any = None,
    **kwargs: Any,
) -> Any:
    """Generates a random value based on the provided target data type.

    Args:
        value_type: Target data type hint, class, or type construct
            (e.g., int, str, dict[str, int], Union[int, str]).
            Annotated[T, ...] is generated as T; its metadata is ignored.
        **kwargs: Additional keyword parameters passed directly to the resolved randomizer.

    Returns:
        Generated random value of the target type, or None if value_type is None.

    Raises:
        RandomizeError: With error_name RANDOMIZE_RESOLVE_NOT_FOUND_ERROR, if no matching randomizer
            callable could be resolved.
        RandomizeError: With error_name RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR, if randomizer
            execution fails unexpectedly. A RandomizeError raised by the randomizer itself
            (e.g. a failed parameter validation) is passed through unchanged.
    """

    # 1. Strip Annotated metadata
    value_type = unwrap_annotated(value_type)

    # 2. Filter out None value input
    if value_type is None:
        return None

    # 3. Resolve randomizer callable or raise error
    randomizer = get_randomizer(value_type)
    if randomizer is None:
        raise_randomizer_not_found(value_type)

    # 4. Inject value_type into kwargs via _value_type_name metadata (if present)
    param_name = getattr(randomizer, "_value_type_name", None)
    if param_name is not None:
        # noinspection PyTypeChecker
        # setdefault guarantees explicit user kwargs take precedence over automatic metadata injection
        kwargs.setdefault(param_name, value_type)

    # 5. Compute and return generated value wrapped in error safety
    try:
        return randomizer(**kwargs)

    # 6. Handle unexpected runtime execution failure
    except Exception as err:
        raise_randomizer_execution_failed(
            value_type=value_type,
            randomizer=randomizer,
            kwargs=kwargs,
            original_exception=err,
        )


_DESIGN_NOTES = """
# randomize Orchestrator Function

## Conceptual Overview
- Type: High-Level Orchestration & Execution Engine.
- Purpose: Primary public facade function used to generate random instances/values for target data types.
- Role in Architecture: Unifies lookup (`get_randomizer`), dynamic parameter injection (`_value_type_name`), 
  and error wrapping into a single, user-facing execution workflow.

## Execution Flow & Architecture

1. **`Annotated` Unwrapping:** 
   - `unwrap_annotated(value_type)` turns `Annotated[T, ...]` into `T`. This happens here as well as in `get_randomizer`, 
     because the unwrapped type is also the one that is injected into type-aware randomizers in step 4.

2. **`None` Guard:** 
   - Returns `None` immediately if `value_type` is `None` (no exception raised).

3. **Resolution Phase:** 
   - Invokes `get_randomizer(value_type)`. If no callable is resolved, raises `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`).

4. **Metadata Parameter Injection (`_value_type_name` mechanism):** 
   - Checks if the resolved callable carries the `_value_type_name` metadata attribute attached 
     by the `@value_type_name` decorator.
   - **Standalone vs. Parameterized Randomizers:** 
     - Simple stand-alone randomizers (like `randomize_bool`) typically take optional keyword arguments 
       (e.g., `true_probability: float = 0.5`) that configure their behavior.
     - Parameterized/Type-aware randomizers (like `randomize_dict`) often process complex type constructs containing 
       subtypes (e.g., `dict[str, int]`). The `@value_type_name("dict_type")` decorator ensures that the target 
       type hint itself is automatically tracked and bound.
   - **Precedence Rule:** If present, `kwargs.setdefault(param_name, value_type)` automatically injects the inspected 
     type hint into the keyword arguments *only if* the user did not explicitly supply it. Explicit user keyword arguments 
     always take precedence over automatic metadata injection, preserving full user control while allowing 
     all default randomizers to be called seamlessly without explicit parameter repetition.

5. **Execution & Exception Wrapping:** 
   - Executes `randomizer(**kwargs)` within a `try-except` guard. 
   - Uncaught runtime exceptions during value generation are caught and wrapped into a `RandomizeError` 
     (`RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`) carrying full diagnostic context (`value_type`, `randomizer`, `kwargs`, `original_exception`).
   - A `RandomizeError` raised by the randomizer (for example a failed parameter validation, or an error from a nested 
     `randomize()` call) is passed through unchanged, so the most specific error always reaches the caller.

## Return & Exception Contract
- **Pass-through return:** Returns `None` only for `value_type=None`.
- **Throws:** Explicitly raises `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`, `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`, or the 
  validation error of the randomizer) when lookups fail or randomizers crash during generation.
"""