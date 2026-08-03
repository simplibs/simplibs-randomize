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