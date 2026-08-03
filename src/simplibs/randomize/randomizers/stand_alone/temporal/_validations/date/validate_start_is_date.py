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