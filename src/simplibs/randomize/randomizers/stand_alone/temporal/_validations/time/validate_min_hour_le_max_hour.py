# Outers
from ......exceptions import RandomizeError


def validate_min_hour_le_max_hour(
    min_hour: int,
    max_hour: int
) -> None:
    """Validates that min_hour is less than or equal to max_hour."""

    if min_hour <= max_hour:
        return

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="min_hour vs max_hour",
        value=(min_hour, max_hour),
        problem=f"min_hour ({min_hour}) is greater than max_hour ({max_hour}).",
        expected="min_hour must be less than or equal to max_hour.",
        how_to_fix=(
            "Ensure min_hour <= max_hour.",
            "Example: randomize_time(min_hour=8, max_hour=16)",
        ),
        context="Validation of hour boundaries in randomize_time().",
        exception=ValueError,
    )