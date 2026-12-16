from datetime import date
# Outers
from ......exceptions import RandomizeError


def validate_start_le_end(
    start: date,
    end: date,
    type_name: str
) -> None:
    """Validates that start date is less than or equal to end date."""

    if start <= end:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_RANGE_ERROR",
        label="start vs end",
        value=(start, end),
        problem=f"start {type_name} ({start}) is after end {type_name} ({end}).",
        expected=f"start {type_name} must be less than or equal to end {type_name}.",
        how_to_fix=(
            "Ensure start <= end.",
            f"Example: randomize_{type_name}(start={type_name}(2020, 1, 1), end={type_name}(2025, 12, 31))",
        ),
        context=f"Validation of {type_name} interval boundaries in randomize_{type_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_start_le_end Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility (Shared / Common).
- Purpose: Enforces that `start` does not exceed `end` (`start <= end`) across temporal randomizers (`randomize_date`, `randomize_datetime`).
- Role in Architecture: Guards temporal range generation against inverted or overlapping invalid calendar intervals using context-aware dynamic code examples.

## Consuming Elements / Target Functions
- `randomize_date`
- `randomize_datetime`

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `start <= end`. Returns silently if valid.
2. **Context Resolution:** Dynamically formats error messages and examples based on `type_name` (`date` or `datetime`).
3. **Structured Raising:** If `start` is chronologically after `end`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""