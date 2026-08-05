# Outers
from ......exceptions import RandomizeError


def validate_min_length_is_non_negative(
    min_length: int
) -> None:
    """Validates that min_length is non-negative (>= 0)."""

    if min_length >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="min_length",
        value=min_length,
        problem=f"The min_length value {min_length} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a min_length value that is 0 or greater.",
        ),
        context="Validation of 'min_length' parameter bounds in randomize_bytes().",
        exception=ValueError,
    )