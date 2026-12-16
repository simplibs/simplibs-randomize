from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_ndigits_is_int(
    ndigits: Any
) -> None:
    """Validates that ndigits is an integer."""

    if type(ndigits) is int:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="ndigits",
        value=ndigits,
        problem=f"Expected an int, but received {type(ndigits).__name__}.",
        expected="An integer value representing the number of decimal places.",
        how_to_fix=(
            "Ensure ndigits is an integer.",
            "Example: randomize_float(ndigits=2)",
        ),
        context="Validation of 'ndigits' parameter type in randomize_float().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_ndigits_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `ndigits` is strictly a Python `int` type in `randomize_float()`.
- Role in Architecture: Guards float rounding precision configuration against invalid types.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(ndigits) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""