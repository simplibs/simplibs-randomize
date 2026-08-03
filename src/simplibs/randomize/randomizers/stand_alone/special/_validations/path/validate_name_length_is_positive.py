# Outers
from ......exceptions import RandomizeError


def validate_name_length_is_positive(
    name_length: int
) -> None:
    """Validates that name_length is greater than 0."""

    if name_length > 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="name_length",
        value=name_length,
        problem=f"The name_length value {name_length} must be greater than 0.",
        expected="An integer greater than 0.",
        how_to_fix=(
            "Provide a positive integer for name_length (e.g., 5, 10).",
        ),
        context="Validation of 'name_length' boundaries in randomize_path().",
        exception=ValueError,
    )