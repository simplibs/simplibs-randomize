# Outers
from ......exceptions import RandomizeError


def validate_min_seconds_is_non_negative(
    min_seconds: int
) -> None:
    """Validates that min_seconds is non-negative (>= 0)."""

    if min_seconds >= 0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="min_seconds",
        value=min_seconds,
        problem=f"The min_seconds value {min_seconds} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a min_seconds value that is 0 or greater.",
        ),
        context="Validation of 'min_seconds' parameter bounds in randomize_timedelta().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_seconds_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `min_seconds` is non-negative (`>= 0`) in `randomize_timedelta()`.
- Role in Architecture: Guards duration generation configurations against negative minimum second bounds.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `min_seconds >= 0`. Returns silently if valid.
2. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""