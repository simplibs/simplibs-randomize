# Outers
from ......exceptions import RandomizeError


def validate_max_hour_in_range(
    max_hour: int
) -> None:
    """Validates that max_hour is between 0 and 23."""

    if 0 <= max_hour <= 23:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="max_hour",
        value=max_hour,
        problem=f"The max_hour value {max_hour} is outside the allowed range [0, 23].",
        expected="An integer hour value in the range 0 <= max_hour <= 23.",
        how_to_fix=(
            "Provide an integer between 0 and 23 for max_hour.",
        ),
        context="Validation of 'max_hour' boundaries in randomize_time().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_hour_in_range Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility.
- Purpose: Enforces that `max_hour` falls within the valid 24-hour range (`0–23`) in `randomize_time()`.
- Role in Architecture: Guards time generation configurations against hours exceeding the standard day cycle.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `0 <= max_hour <= 23`. Returns silently if valid.
2. **Structured Raising:** If out of bounds, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""