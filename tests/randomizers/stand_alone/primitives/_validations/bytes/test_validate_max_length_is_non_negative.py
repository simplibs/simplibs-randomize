# Outers
from ......exceptions import RandomizeError


def validate_max_length_is_non_negative(
    max_length: int
) -> None:
    """Validates that max_length is non-negative (>= 0)."""

    if max_length >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="max_length",
        value=max_length,
        problem=f"The max_length value {max_length} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_length value that is 0 or greater.",
        ),
        context="Validation of 'max_length' parameter bounds in randomize_bytes().",
        exception=ValueError,
    )