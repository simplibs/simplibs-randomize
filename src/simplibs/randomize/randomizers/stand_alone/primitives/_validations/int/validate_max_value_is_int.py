from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_value_is_int(
    max_value: Any
) -> None:
    """Validates that max_value is an integer."""

    if type(max_value) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_value",
        value=max_value,
        problem=f"Expected an int, but received {type(max_value).__name__}.",
        expected="An integer value for max_value.",
        how_to_fix=(
            "Ensure you pass an integer for max_value.",
            "Example: randomize_int(max_value=1000)",
        ),
        context="Validation of 'max_value' parameter type in randomize_int().",
        exception=TypeError,
    )