from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_hour_is_int(
    max_hour: Any
) -> None:
    """Validates that max_hour is an integer."""

    if type(max_hour) is int:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="max_hour",
        value=max_hour,
        problem=f"Expected an int, but received {type(max_hour).__name__}.",
        expected="An integer between 0 and 23.",
        how_to_fix=(
            "Ensure you pass an integer value for max_hour.",
            "Example: randomize_time(max_hour=17)",
        ),
        context="Validation of 'max_hour' parameter type in randomize_time().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_hour_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `max_hour` is strictly a Python `int` type in `randomize_time()`.
- Role in Architecture: Guards time generation configurations against non-integer maximum hour inputs.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(max_hour) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""