# Outers
from ......exceptions import RandomizeError


def validate_min_hour_le_max_hour(
    min_hour: int,
    max_hour: int
) -> None:
    """Validates that min_hour is less than or equal to max_hour."""

    if min_hour <= max_hour:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_RANGE_ERROR",
        label="min_hour vs max_hour",
        value=(min_hour, max_hour),
        problem=f"min_hour ({min_hour}) is greater than max_hour ({max_hour}).",
        expected="min_hour must be less than or equal to max_hour.",
        how_to_fix=(
            "Ensure min_hour <= max_hour.",
            "Example: randomize_time(min_hour=8, max_hour=16)",
        ),
        context="Validation of hour boundaries in randomize_time().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_hour_le_max_hour Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility.
- Purpose: Enforces that `min_hour` does not exceed `max_hour` (`min_hour <= max_hour`) in `randomize_time()`.
- Role in Architecture: Guards time generation against inverted or overlapping invalid hour intervals.

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `min_hour <= max_hour`. Returns silently if valid.
2. **Structured Raising:** If `min_hour` is greater than `max_hour`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""