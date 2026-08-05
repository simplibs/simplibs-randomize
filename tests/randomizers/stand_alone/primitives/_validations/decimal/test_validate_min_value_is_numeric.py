from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_value_is_numeric(
    min_value: Any
) -> None:
    """Validates that min_value is a float or int."""

    if type(min_value) in (float, int):
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="min_value",
        value=min_value,
        problem=f"Expected float or int, but received {type(min_value).__name__}.",
        expected="A numeric value (float or int) for min_value.",
        how_to_fix=(
            "Ensure you pass a float or integer for min_value.",
            "Example: randomize_decimal(min_value=0.0)",
        ),
        context="Validation of 'min_value' parameter type in randomize_decimal().",
        exception=TypeError,
    )