# Outers
from ......exceptions import RandomizeError


def validate_max_attempts_is_non_negative(
    max_attempts: int
) -> None:
    """Validates that max_attempts is non-negative (>= 0)."""

    if max_attempts >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="max_attempts",
        value=max_attempts,
        problem=f"The max_attempts value {max_attempts} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_attempts value that is 0 or greater.",
        ),
        context="Validation of 'max_attempts' parameter bounds in randomize_set().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_attempts_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `max_attempts` is non-negative (`>= 0`) in `randomize_set()`.
- Role in Architecture: Guards set generation configurations against negative maximum attempt bounds.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `max_attempts >= 0`. Returns silently if valid.
2. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""