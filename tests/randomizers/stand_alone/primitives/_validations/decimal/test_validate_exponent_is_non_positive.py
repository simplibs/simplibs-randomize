# Outers
from ......exceptions import RandomizeError


def validate_exponent_is_non_positive(
    exponent: int
) -> None:
    """Validates that exponent is non-positive (<= 0)."""

    if exponent <= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="exponent",
        value=exponent,
        problem=f"The exponent value {exponent} cannot be positive.",
        expected="An integer less than or equal to 0 (e.g., -2 for 0.01).",
        how_to_fix=(
            "Provide a non-positive integer for exponent (e.g., -2, -4, 0).",
        ),
        context="Validation of 'exponent' boundaries in randomize_decimal().",
        exception=ValueError,
    )