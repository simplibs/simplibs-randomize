# Outers
from ......exceptions import RandomizeError


def validate_ndigits_is_non_negative(
    ndigits: int
) -> None:
    """Validates that ndigits is non-negative (>= 0)."""

    if ndigits >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="ndigits",
        value=ndigits,
        problem=f"The ndigits value {ndigits} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a non-negative integer for ndigits (e.g., 0, 2, 4).",
        ),
        context="Validation of 'ndigits' boundaries in randomize_float().",
        exception=ValueError,
    )