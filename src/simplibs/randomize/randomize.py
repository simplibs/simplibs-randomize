from typing import Any, Callable
# Inners
from .get_randomizer import get_randomizer
from .tools import (
    raise_randomizer_execution_failed,
    raise_randomizer_not_found
)


def randomize(
    value_type: Any = None,
    **kwargs: Any,
) -> Any:
    """Generates a random value based on the provided target data type.

    Args:
        value_type: Target data type hint, class, or type construct
            (e.g., int, str, dict[str, int], Union[int, str]).
        **kwargs: Additional keyword parameters passed directly to the resolved randomizer.

    Returns:
        Generated random value of the target type, or None if value_type is None.

    Raises:
        RandomizerNotFoundError: If no matching randomizer callable could be resolved.
        RandomizerExecutionFailedError: If randomizer execution fails unexpectedly.
    """

    # 1. Filter out None value input
    if value_type is None:
        return None

    # 2. Resolve randomizercallable or raise error
    randomizer = get_randomizer(value_type)
    if randomizer is None:
        raise_randomizer_not_found(value_type)

    # 3. Inject value_type into kwargs via _value_type_name metadata (if present)
    param_name = getattr(randomizer, "_value_type_name", None)
    if param_name is not None:
        # noinspection PyTypeChecker
        # setdefault guarantees explicit user kwargs take precedence over automatic metadata injection
        kwargs.setdefault(param_name, value_type)

    # 4. Compute and return generated value wrapped in error safety
    try:
        return randomizer(**kwargs)

    # 5. Handle unexpected runtime execution failure
    except Exception as err:
        randomizer: Callable[..., Any]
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

1. **`None` Guard:** 
   - Returns `None` immediately if `value_type` is `None` (no exception raised).

2. **Resolution Phase:** 
   - Invokes `get_randomizer(value_type)`. If no callable is resolved, raises `RandomizerNotFoundError`.

3. **Metadata Parameter Injection (`_value_type_name` mechanism):** 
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

4. **Execution & Exception Wrapping:** 
   - Executes `randomizer(**kwargs)` within a `try-except` guard. 
   - Uncaught runtime exceptions during value generation are caught and wrapped into a domain-specific 
     `RandomizerExecutionFailedError` carrying full diagnostic context (`value_type`, `randomizer`, `kwargs`, `original_exception`).

## Return & Exception Contract
- **Pass-through return:** Returns `None` only for `value_type=None`.
- **Throws:** Explicitly raises library exceptions (`RandomizerNotFoundError`, `RandomizerExecutionFailedError`) 
  when lookups fail or randomizers crash during generation.
"""