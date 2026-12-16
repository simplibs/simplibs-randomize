from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_seconds_is_int(
    min_seconds: Any
) -> None:
    """Validates that min_seconds is an integer."""

    if type(min_seconds) is int:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="min_seconds",
        value=min_seconds,
        problem=f"Expected an int, but received {type(min_seconds).__name__}.",
        expected="A non-negative integer representing minimum seconds.",
        how_to_fix=(
            "Ensure you pass an integer value for min_seconds.",
            "Example: randomize_timedelta(min_seconds=0)",
        ),
        context="Validation of 'min_seconds' parameter type in randomize_timedelta().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_min_seconds_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `min_seconds` is strictly a Python `int` type in `randomize_timedelta()`.
- Role in Architecture: Guards timedelta duration configurations against non-integer minimum second inputs.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(min_seconds) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""