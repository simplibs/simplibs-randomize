from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_exponent_is_int(
    exponent: Any
) -> None:
    """Validates that exponent is an integer."""

    if type(exponent) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="exponent",
        value=exponent,
        problem=f"Expected an int, but received {type(exponent).__name__}.",
        expected="An integer exponent (e.g., -2 for hundredths).",
        how_to_fix=(
            "Ensure exponent is an integer.",
            "Example: randomize_decimal(exponent=-2)",
        ),
        context="Validation of 'exponent' parameter type in randomize_decimal().",
        exception=TypeError,
    )