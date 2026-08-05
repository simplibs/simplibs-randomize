from datetime import datetime
# Outers
from ......exceptions import RandomizeError


def validate_start_le_end(
    start: datetime,
    end: datetime
) -> None:
    """Validates that start datetime is less than or equal to end datetime."""

    if start <= end:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="start vs end",
        value=(start, end),
        problem=f"start datetime ({start}) is after end datetime ({end}).",
        expected="start datetime must be less than or equal to end datetime.",
        how_to_fix=(
            "Ensure start <= end.",
            "Example: randomize_datetime(start=datetime(2020, 1, 1), end=datetime(2025, 12, 31))",
        ),
        context="Validation of datetime interval boundaries in randomize_datetime().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_start_le_end Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility.
- Purpose: Enforces that `start` does not exceed `end` (`start <= end`) in `randomize_datetime()`.
- Role in Architecture: Guards timestamp generation against inverted or overlapping invalid datetime intervals.

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `start <= end`. Returns silently if valid.
2. **Structured Raising:** If `start` is chronologically after `end`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""