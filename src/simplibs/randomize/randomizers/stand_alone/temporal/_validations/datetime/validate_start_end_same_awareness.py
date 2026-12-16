from datetime import datetime
# Outers
from ......exceptions import RandomizeError


def validate_start_end_same_awareness(
    start: datetime,
    end: datetime,
) -> None:
    """Validates that start and end are both naive or both timezone-aware."""

    if (start.utcoffset() is None) == (end.utcoffset() is None):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR",
        label="start vs end",
        value=(start, end),
        problem=(
            "One of start and end has a timezone and the other has none.",
            f"start: {'timezone-aware' if start.utcoffset() is not None else 'naive'}, "
            f"end: {'timezone-aware' if end.utcoffset() is not None else 'naive'}.",
        ),
        expected="Both bounds naive, or both bounds timezone-aware.",
        how_to_fix=(
            "Give both bounds a timezone, or none of them.",
            "Example: randomize_datetime(start=datetime(2020, 1, 1, tzinfo=timezone.utc), end=datetime(2025, 12, 31, tzinfo=timezone.utc))",
        ),
        context="Validation of the interval boundaries in randomize_datetime().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_start_end_same_awareness Exception Helper

## Conceptual Overview
- Type: Conditional Value Validation Utility.
- Purpose: Enforces that `start` and `end` of `randomize_datetime()` are either both naive or both timezone-aware.
- Role in Architecture: Python cannot compare or subtract a naive and an aware `datetime`. Without this check the very first
  comparison (`start <= end`) raised a bare `TypeError`; now it is a `RandomizeError` with an explanation.
  The wrapped exception is still `TypeError`, as it was.

## Execution Flow & Architecture

1. **Awareness Check:** A `datetime` is aware when `utcoffset()` is not `None`. Returns silently when both bounds agree.
2. **Structured Raising:** Otherwise raises a `RandomizeError` wrapping a `TypeError` that names which bound is which.
"""
