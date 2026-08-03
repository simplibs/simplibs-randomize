from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_hour_is_int(
    max_hour: Any
) -> None:
    """Validates that max_hour is an integer."""

    if type(max_hour) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_hour",
        value=max_hour,
        problem=f"Expected an int, but received {type(max_hour).__name__}.",
        expected="An integer between 0 and 23.",
        how_to_fix=(
            "Ensure you pass an integer value for max_hour.",
            "Example: randomize_time(max_hour=17)",
        ),
        context="Validation of 'max_hour' parameter type in randomize_time().",
        exception=TypeError,
    )