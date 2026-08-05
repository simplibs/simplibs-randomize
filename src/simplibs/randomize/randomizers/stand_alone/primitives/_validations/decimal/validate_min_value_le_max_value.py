from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_value_le_max_value(
    min_value: Any,
    max_value: Any
) -> None:
    """Validates that min_value is less than or equal to max_value."""

    if min_value <= max_value:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="min_value vs max_value",
        value=(min_value, max_value),
        problem=f"min_value ({min_value}) is greater than max_value ({max_value}).",
        expected="min_value must be less than or equal to max_value.",
        how_to_fix=(
            "Ensure min_value <= max_value.",
            "Example: randomize_decimal(min_value=0.0, max_value=100.0)",
        ),
        context="Validation of boundaries in randomize_decimal().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_value_le_max_value Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility.
- Purpose: Enforces that `min_value` does not exceed `max_value` (`min_value <= max_value`) in `randomize_decimal()`.
- Role in Architecture: Guards decimal range generation against inverted boundary intervals.

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `min_value <= max_value`. Returns silently if valid.
2. **Structured Raising:** If `min_value` is greater than `max_value`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""