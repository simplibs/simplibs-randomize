from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_length_is_int(
    max_length: Any
) -> None:
    """Validates that max_length is an integer."""

    if type(max_length) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_length",
        value=max_length,
        problem=f"Expected an int, but received {type(max_length).__name__}.",
        expected="A non-negative integer representing the maximum string length.",
        how_to_fix=(
            "Ensure you pass an integer value for max_length.",
            "Example: randomize_str(max_length=15)",
        ),
        context="Validation of 'max_length' parameter type in randomize_str().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_length_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `max_length` is strictly a Python `int` type in `randomize_str()`.
- Role in Architecture: Guards string generation configurations against non-integer maximum length bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(max_length) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""