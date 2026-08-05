from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_value_is_numeric(
    max_value: Any
) -> None:
    """Validates that max_value is a float or int."""

    if type(max_value) in (float, int):
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_value",
        value=max_value,
        problem=f"Expected float or int, but received {type(max_value).__name__}.",
        expected="A numeric value (float or int) for max_value.",
        how_to_fix=(
            "Ensure you pass a float or integer for max_value.",
            "Example: randomize_decimal(max_value=1000.0)",
        ),
        context="Validation of 'max_value' parameter type in randomize_decimal().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_value_is_numeric Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `max_value` is either a Python `float` or `int` type in `randomize_decimal()`.
- Role in Architecture: Guards decimal range configurations against non-numeric maximum boundaries.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(max_value) in (float, int)` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""