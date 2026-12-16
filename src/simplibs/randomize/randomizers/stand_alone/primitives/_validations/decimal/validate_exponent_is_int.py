from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_exponent_is_int(
    exponent: Any
) -> None:
    """Validates that exponent is an integer."""

    if type(exponent) is int:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="exponent",
        value=exponent,
        problem=f"Expected an int, but received {type(exponent).__name__}.",
        expected="An integer exponent (e.g., -2 for hundredths).",
        how_to_fix=(
            "Ensure exponent is an integer.",
            "Example: randomize_decimal(exponent=-2)",
        ),
        context="Validation of 'exponent' parameter type in randomize_decimal().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_exponent_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `exponent` is strictly a Python `int` type in `randomize_decimal()`.
- Role in Architecture: Guards decimal precision configuration against invalid types.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(exponent) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""