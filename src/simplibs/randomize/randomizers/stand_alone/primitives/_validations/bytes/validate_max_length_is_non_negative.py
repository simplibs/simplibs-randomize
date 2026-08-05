# Outers
from ......exceptions import RandomizeError


def validate_max_length_is_non_negative(
    max_length: int
) -> None:
    """Validates that max_length is non-negative (>= 0)."""

    if max_length >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="max_length",
        value=max_length,
        problem=f"The max_length value {max_length} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_length value that is 0 or greater.",
        ),
        context="Validation of 'max_length' parameter bounds in randomize_bytes().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_length_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `max_length` is not negative (`>= 0`) in `randomize_bytes()`.
- Role in Architecture: Guards byte sequence length boundaries against invalid negative bounds.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `max_length >= 0`. Returns silently if valid.
2. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""