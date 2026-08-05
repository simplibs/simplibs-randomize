# Outers
from ......exceptions import RandomizeError


def validate_min_seconds_le_max_seconds(
    min_seconds: int,
    max_seconds: int
) -> None:
    """Validates that min_seconds is less than or equal to max_seconds."""

    if min_seconds <= max_seconds:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="min_seconds vs max_seconds",
        value=(min_seconds, max_seconds),
        problem=f"min_seconds ({min_seconds}) is greater than max_seconds ({max_seconds}).",
        expected="min_seconds must be less than or equal to max_seconds.",
        how_to_fix=(
            "Ensure min_seconds <= max_seconds.",
            "Example: randomize_timedelta(min_seconds=0, max_seconds=3600)",
        ),
        context="Validation of range bounds in randomize_timedelta().",
        exception=ValueError,
    )