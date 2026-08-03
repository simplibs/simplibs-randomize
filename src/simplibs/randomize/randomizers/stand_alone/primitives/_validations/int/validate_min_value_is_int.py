from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_value_is_int(
    min_value: Any
) -> None:
    """Validates that min_value is an integer."""

    if type(min_value) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="min_value",
        value=min_value,
        problem=f"Expected an int, but received {type(min_value).__name__}.",
        expected="An integer value for min_value.",
        how_to_fix=(
            "Ensure you pass an integer for min_value.",
            "Example: randomize_int(min_value=0)",
        ),
        context="Validation of 'min_value' parameter type in randomize_int().",
        exception=TypeError,
    )