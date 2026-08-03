# Outers
from ......exceptions import RandomizeError


def validate_max_seconds_is_non_negative(
    max_seconds: int
) -> None:
    """Validates that max_seconds is non-negative (>= 0)."""

    if max_seconds >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="max_seconds",
        value=max_seconds,
        problem=f"The max_seconds value {max_seconds} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_seconds value that is 0 or greater.",
        ),
        context="Validation of 'max_seconds' parameter bounds in randomize_timedelta().",
        exception=ValueError,
    )