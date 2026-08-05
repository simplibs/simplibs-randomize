from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_attempts_is_int(
    max_attempts: Any,
) -> None:
    """Validates that max_attempts is an integer."""

    if type(max_attempts) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_attempts",
        value=max_attempts,
        problem=f"Expected an int, but received {type(max_attempts).__name__}.",
        expected="A non-negative integer representing the maximum number of attempts to generate unique items.",
        how_to_fix=(
            "Ensure you pass an integer value for max_attempts.",
            "Example: randomize_set(set[str], max_attempts=50)",
        ),
        context="Validation of 'max_attempts' parameter type in randomize_set().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_attempts_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `max_attempts` is strictly a Python `int` type in `randomize_set()`.
- Role in Architecture: Guards set generation configurations against non-integer maximum attempt bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(max_attempts) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""