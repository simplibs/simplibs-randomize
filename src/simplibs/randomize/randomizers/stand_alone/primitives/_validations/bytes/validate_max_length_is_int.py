from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_length_is_int(
    max_length: Any
) -> None:
    """Validates that max_length is an integer."""

    if type(max_length) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_length",
        value=max_length,
        problem=f"Expected an int, but received {type(max_length).__name__}.",
        expected="A non-negative integer representing the maximum bytes length.",
        how_to_fix=(
            "Ensure you pass an integer value for max_length.",
            "Example: randomize_bytes(max_length=20)",
        ),
        context="Validation of 'max_length' parameter type in randomize_bytes().",
        exception=TypeError,
    )