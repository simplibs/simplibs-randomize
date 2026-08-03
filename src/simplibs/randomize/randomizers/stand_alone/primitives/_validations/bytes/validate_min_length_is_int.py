from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_length_is_int(
    min_length: Any
) -> None:
    """Validates that min_length is an integer."""

    if type(min_length) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="min_length",
        value=min_length,
        problem=f"Expected an int, but received {type(min_length).__name__}.",
        expected="A non-negative integer representing the minimum bytes length.",
        how_to_fix=(
            "Ensure you pass an integer value for min_length.",
            "Example: randomize_bytes(min_length=10)",
        ),
        context="Validation of 'min_length' parameter type in randomize_bytes().",
        exception=TypeError,
    )