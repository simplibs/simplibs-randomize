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