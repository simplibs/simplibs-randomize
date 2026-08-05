from datetime import datetime
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_start_is_datetime(
    start: Any
) -> None:
    """Validates that start parameter is a datetime instance."""

    if type(start) is datetime:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="start",
        value=start,
        problem=f"Expected a datetime instance, but received {type(start).__name__}.",
        expected="A datetime.datetime instance.",
        how_to_fix=(
            "Ensure you pass a datetime object for start.",
            "Example: randomize_datetime(start=datetime(2020, 1, 1))",
        ),
        context="Validation of 'start' parameter type in randomize_datetime().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_start_is_datetime Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `start` is strictly a Python `datetime.datetime` type in `randomize_datetime()`.
- Role in Architecture: Guards datetime range generation configurations against non-datetime lower bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(start) is datetime` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""