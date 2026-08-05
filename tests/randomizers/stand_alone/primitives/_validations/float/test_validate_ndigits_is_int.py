from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_ndigits_is_int(
    ndigits: Any
) -> None:
    """Validates that ndigits is an integer."""

    if type(ndigits) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="ndigits",
        value=ndigits,
        problem=f"Expected an int, but received {type(ndigits).__name__}.",
        expected="An integer value representing the number of decimal places.",
        how_to_fix=(
            "Ensure ndigits is an integer.",
            "Example: randomize_float(ndigits=2)",
        ),
        context="Validation of 'ndigits' parameter type in randomize_float().",
        exception=TypeError,
    )