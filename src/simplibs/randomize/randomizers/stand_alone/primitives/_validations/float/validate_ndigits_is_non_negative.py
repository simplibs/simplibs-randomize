# Outers
from ......exceptions import RandomizeError


def validate_ndigits_is_non_negative(
    ndigits: int
) -> None:
    """Validates that ndigits is non-negative (>= 0)."""

    if ndigits >= 0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="ndigits",
        value=ndigits,
        problem=f"The ndigits value {ndigits} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a non-negative integer for ndigits (e.g., 0, 2, 4).",
        ),
        context="Validation of 'ndigits' boundaries in randomize_float().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_ndigits_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `ndigits` is non-negative (`>= 0`) in `randomize_float()`.
- Role in Architecture: Guards float rounding precision scale against negative decimal places.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `ndigits >= 0`. Returns silently if valid.
2. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""