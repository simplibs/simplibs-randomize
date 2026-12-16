from typing import Any, Callable, NoReturn
# Outers
from ...exceptions import RandomizeError
# Inners
from ._get_randomizer_signature import _get_randomizer_signature


def raise_randomizer_execution_failed(
    value_type: Any,
    randomizer: Callable[..., Any],
    kwargs: dict[str, Any],
    original_exception: Exception,
) -> NoReturn:
    """Raises an exception indicating that an error occurred during randomizer execution.

    If the passed exception is already of type RandomizeError, it is re-raised directly
    without any additional wrapping.
    """
    # 1. If it is our domain exception, simply let it pass through
    if isinstance(original_exception, RandomizeError):
        raise original_exception

    # 2. Wrap unexpected errors into a structured exception
    rand_name = getattr(randomizer, "__name__", str(randomizer))
    type_name = getattr(value_type, "__name__", str(value_type))

    raise RandomizeError(
        error_name="RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR",
        exception=original_exception,
        label="value_type",
        value=value_type,
        problem=(
            "An unexpected error occurred during randomizer execution.",
            f"Function '{rand_name}' failed to generate a value.",
        ),
        expected="Successful execution of the randomizer callable.",
        context=(
            f"Target type: {type_name}",
            f"Executed randomizer: {rand_name}()",
            f"Passed kwargs: {kwargs}",
            f"Accepted signature: {_get_randomizer_signature(randomizer)}",
        ),
        how_to_fix=(
            "Verify that passed keyword arguments match the function signature.",
            f"Check the internal logic inside '{rand_name}()'.",
            "Inspect the underlying intercepted exception below for details.",
        ),
    )


_DESIGN_NOTES = """
# raise_randomizer_execution_failed Exception Helper

## Conceptual Overview
- Type: Exception Raising & Interception Utility.
- Purpose: Safely intercepts runtime errors occurring during randomizer execution and wraps them into a structured `RandomizeError`.
- Role in Architecture: Acts as a safeguard in the execution pipeline, preventing raw, unhandled third-party or internal exceptions from leaking without context.

## Execution Flow & Architecture

1. **Pass-through Check:** Inspects whether the caught `original_exception` is already an instance of `RandomizeError`. If so, it re-raises it immediately to preserve original domain error details.
2. **Name Resolution:** Safely extracts string representations for both the target `value_type` and the `randomizer` callable for rich diagnostic logging.
3. **Structured Wrapping:** Instantiates and raises a comprehensive `RandomizeError` containing metadata, current parameters (`kwargs`), the accepted signature of the randomizer, and actionable troubleshooting steps.
   The first hint is the check of the keyword arguments, because a call with a wrong argument is the most common cause of this error; only then the internal logic of the randomizer is mentioned.
"""