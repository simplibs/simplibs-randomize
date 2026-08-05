from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_hour_is_int(
    min_hour: Any
) -> None:
    """Validates that min_hour is an integer."""

    if type(min_hour) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="min_hour",
        value=min_hour,
        problem=f"Expected an int, but received {type(min_hour).__name__}.",
        expected="An integer between 0 and 23.",
        how_to_fix=(
            "Ensure you pass an integer value for min_hour.",
            "Example: randomize_time(min_hour=8)",
        ),
        context="Validation of 'min_hour' parameter type in randomize_time().",
        exception=TypeError,
    )