from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_seconds_is_int(
    max_seconds: Any
) -> None:
    """Validates that max_seconds is an integer."""

    if type(max_seconds) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_seconds",
        value=max_seconds,
        problem=f"Expected an int, but received {type(max_seconds).__name__}.",
        expected="A non-negative integer representing maximum seconds.",
        how_to_fix=(
            "Ensure you pass an integer value for max_seconds.",
            "Example: randomize_timedelta(max_seconds=86400)",
        ),
        context="Validation of 'max_seconds' parameter type in randomize_timedelta().",
        exception=TypeError,
    )