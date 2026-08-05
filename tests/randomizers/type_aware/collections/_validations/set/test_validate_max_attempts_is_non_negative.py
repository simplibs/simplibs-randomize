# Outers
from ......exceptions import RandomizeError


def validate_max_attempts_is_non_negative(
    max_attempts: int
) -> None:
    """Validates that max_attempts is non-negative (>= 0)."""

    if max_attempts >= 0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="max_attempts",
        value=max_attempts,
        problem=f"The max_attempts value {max_attempts} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_attempts value that is 0 or greater.",
        ),
        context="Validation of 'max_attempts' parameter bounds in randomize_set().",
        exception=ValueError,
    )
