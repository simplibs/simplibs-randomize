from datetime import date
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_end_is_date(
    end: Any
) -> None:
    """Validates that end parameter is a date instance."""

    if type(end) is date:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="end",
        value=end,
        problem=f"Expected a date instance, but received {type(end).__name__}.",
        expected="A datetime.date instance.",
        how_to_fix=(
            "Ensure you pass a date object for end.",
            "Example: randomize_date(end=date(2025, 12, 31))",
        ),
        context="Validation of 'end' parameter type in randomize_date().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_end_is_date Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `end` is strictly a Python `datetime.date` type in `randomize_date()`.
- Role in Architecture: Guards date range generation configurations against non-date upper bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(end) is date` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""