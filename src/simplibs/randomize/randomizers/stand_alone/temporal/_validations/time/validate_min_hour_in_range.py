# Outers
from ......exceptions import RandomizeError


def validate_min_hour_in_range(
    min_hour: int
) -> None:
    """Validates that min_hour is between 0 and 23."""

    if 0 <= min_hour <= 23:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="min_hour",
        value=min_hour,
        problem=f"The min_hour value {min_hour} is outside the allowed range [0, 23].",
        expected="An integer hour value in the range 0 <= min_hour <= 23.",
        how_to_fix=(
            "Provide an integer between 0 and 23 for min_hour.",
        ),
        context="Validation of 'min_hour' boundaries in randomize_time().",
        exception=ValueError,
    )