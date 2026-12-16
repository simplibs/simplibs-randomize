# Outers
from ......exceptions import RandomizeError


def validate_min_seconds_le_max_seconds(
    min_seconds: int,
    max_seconds: int
) -> None:
    """Validates that min_seconds is less than or equal to max_seconds."""

    if min_seconds <= max_seconds:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_RANGE_ERROR",
        label="min_seconds vs max_seconds",
        value=(min_seconds, max_seconds),
        problem=f"min_seconds ({min_seconds}) is greater than max_seconds ({max_seconds}).",
        expected="min_seconds must be less than or equal to max_seconds.",
        how_to_fix=(
            "Ensure min_seconds <= max_seconds.",
            "Example: randomize_timedelta(min_seconds=0, max_seconds=3600)",
        ),
        context="Validation of range bounds in randomize_timedelta().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_seconds_le_max_seconds Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility.
- Purpose: Enforces that `min_seconds` does not exceed `max_seconds` (`min_seconds <= max_seconds`) in `randomize_timedelta()`.
- Role in Architecture: Guards duration generation against inverted or overlapping invalid interval bounds.

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `min_seconds <= max_seconds`. Returns silently if valid.
2. **Structured Raising:** If `min_seconds` is greater than `max_seconds`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""