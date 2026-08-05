from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_length_is_int(
    min_length: Any
) -> None:
    """Validates that min_length is an integer."""

    if type(min_length) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="min_length",
        value=min_length,
        problem=f"Expected an int, but received {type(min_length).__name__}.",
        expected="A non-negative integer representing the minimum string length.",
        how_to_fix=(
            "Ensure you pass an integer value for min_length.",
            "Example: randomize_str(min_length=5)",
        ),
        context="Validation of 'min_length' parameter type in randomize_str().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_min_length_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `min_length` is strictly a Python `int` type in `randomize_str()`.
- Role in Architecture: Guards string generation configurations against non-integer minimum length bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(min_length) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""