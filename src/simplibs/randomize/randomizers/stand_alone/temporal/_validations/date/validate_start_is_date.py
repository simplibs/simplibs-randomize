from datetime import date
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_start_is_date(
    start: Any
) -> None:
    """Validates that start parameter is a date instance."""

    if type(start) is date:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="start",
        value=start,
        problem=f"Expected a date instance, but received {type(start).__name__}.",
        expected="A datetime.date instance.",
        how_to_fix=(
            "Ensure you pass a date object for start.",
            "Example: randomize_date(start=date(2020, 1, 1))",
        ),
        context="Validation of 'start' parameter type in randomize_date().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_start_is_date Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `start` is strictly a Python `datetime.date` type in `randomize_date()`.
- Role in Architecture: Guards date range generation configurations against non-date lower bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(start) is date` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""