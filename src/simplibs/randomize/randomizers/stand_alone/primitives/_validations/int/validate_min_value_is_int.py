from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_value_is_int(
    min_value: Any
) -> None:
    """Validates that min_value is an integer."""

    if type(min_value) is int:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="min_value",
        value=min_value,
        problem=f"Expected an int, but received {type(min_value).__name__}.",
        expected="An integer value for min_value.",
        how_to_fix=(
            "Ensure you pass an integer for min_value.",
            "Example: randomize_int(min_value=0)",
        ),
        context="Validation of 'min_value' parameter type in randomize_int().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_min_value_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `min_value` is strictly a Python `int` type in `randomize_int()`.
- Role in Architecture: Guards integer range configurations against non-integer minimum boundaries.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(min_value) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""