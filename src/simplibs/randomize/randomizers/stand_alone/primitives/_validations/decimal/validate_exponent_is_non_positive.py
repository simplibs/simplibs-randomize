# Outers
from ......exceptions import RandomizeError


def validate_exponent_is_non_positive(
    exponent: int
) -> None:
    """Validates that exponent is non-positive (<= 0)."""

    if exponent <= 0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="exponent",
        value=exponent,
        problem=f"The exponent value {exponent} cannot be positive.",
        expected="An integer less than or equal to 0 (e.g., -2 for 0.01).",
        how_to_fix=(
            "Provide a non-positive integer for exponent (e.g., -2, -4, 0).",
        ),
        context="Validation of 'exponent' boundaries in randomize_decimal().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_exponent_is_non_positive Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `exponent` is non-positive (`<= 0`) in `randomize_decimal()`.
- Role in Architecture: Guards decimal precision scale against positive exponents that would cause multiplying rather than fractional quantizing.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `exponent <= 0`. Returns silently if valid.
2. **Structured Raising:** If positive, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""