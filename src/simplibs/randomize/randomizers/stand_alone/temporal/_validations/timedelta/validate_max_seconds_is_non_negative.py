# Outers
from ......exceptions import RandomizeError


def validate_max_seconds_is_non_negative(
    max_seconds: int
) -> None:
    """Validates that max_seconds is non-negative (>= 0)."""

    if max_seconds >= 0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="max_seconds",
        value=max_seconds,
        problem=f"The max_seconds value {max_seconds} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_seconds value that is 0 or greater.",
        ),
        context="Validation of 'max_seconds' parameter bounds in randomize_timedelta().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_seconds_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `max_seconds` is non-negative (`>= 0`) in `randomize_timedelta()`.
- Role in Architecture: Guards duration generation configurations against negative maximum second bounds.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `max_seconds >= 0`. Returns silently if valid.
2. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""