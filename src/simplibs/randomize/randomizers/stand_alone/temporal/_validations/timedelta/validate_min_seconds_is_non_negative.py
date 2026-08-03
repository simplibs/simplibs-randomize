# Outers
from ......exceptions import RandomizeError


def validate_min_seconds_is_non_negative(
    min_seconds: int
) -> None:
    """Validates that min_seconds is non-negative (>= 0)."""

    if min_seconds >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="min_seconds",
        value=min_seconds,
        problem=f"The min_seconds value {min_seconds} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a min_seconds value that is 0 or greater.",
        ),
        context="Validation of 'min_seconds' parameter bounds in randomize_timedelta().",
        exception=ValueError,
    )