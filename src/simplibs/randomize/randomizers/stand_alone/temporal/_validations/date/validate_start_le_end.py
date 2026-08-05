from datetime import date
# Outers
from ......exceptions import RandomizeError


def validate_start_le_end(
    start: date,
    end: date
) -> None:
    """Validates that start date is less than or equal to end date."""

    if start <= end:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="start vs end",
        value=(start, end),
        problem=f"start date ({start}) is after end date ({end}).",
        expected="start date must be less than or equal to end date.",
        how_to_fix=(
            "Ensure start <= end.",
            "Example: randomize_date(start=date(2020, 1, 1), end=date(2025, 12, 31))",
        ),
        context="Validation of date interval boundaries in randomize_date().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_start_le_end Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility.
- Purpose: Enforces that `start` does not exceed `end` (`start <= end`) in `randomize_date()`.
- Role in Architecture: Guards date generation against inverted or overlapping invalid calendar intervals.

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `start <= end`. Returns silently if valid.
2. **Structured Raising:** If `start` is chronologically after `end`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""