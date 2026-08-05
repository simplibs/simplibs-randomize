from datetime import datetime
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_end_is_datetime(
    end: Any
) -> None:
    """Validates that end parameter is a datetime instance."""

    if type(end) is datetime:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="end",
        value=end,
        problem=f"Expected a datetime instance, but received {type(end).__name__}.",
        expected="A datetime.datetime instance.",
        how_to_fix=(
            "Ensure you pass a datetime object for end.",
            "Example: randomize_datetime(end=datetime(2025, 12, 31))",
        ),
        context="Validation of 'end' parameter type in randomize_datetime().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_end_is_datetime Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `end` is strictly a Python `datetime.datetime` type in `randomize_datetime()`.
- Role in Architecture: Guards datetime range generation configurations against non-datetime upper bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(end) is datetime` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""