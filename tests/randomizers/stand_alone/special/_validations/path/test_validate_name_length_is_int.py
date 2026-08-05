from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_name_length_is_int(
    name_length: Any
) -> None:
    """Validates that name_length is an integer."""

    if type(name_length) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="name_length",
        value=name_length,
        problem=f"Expected an int, but received {type(name_length).__name__}.",
        expected="A positive integer representing filename length.",
        how_to_fix=(
            "Ensure you pass an integer value for name_length.",
            "Example: randomize_path(name_length=10)",
        ),
        context="Validation of 'name_length' parameter type in randomize_path().",
        exception=TypeError,
    )