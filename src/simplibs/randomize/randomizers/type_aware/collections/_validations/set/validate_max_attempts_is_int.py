from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_attempts_is_int(
    max_attempts: Any,
) -> None:
    """Validates that max_attempts is an integer."""

    if type(max_attempts) is int:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_attempts",
        value=max_attempts,
        problem=f"Expected an int, but received {type(max_attempts).__name__}.",
        expected="A non-negative integer representing the maximum number of attempts to generate unique items.",
        how_to_fix=(
            "Ensure you pass an integer value for max_attempts.",
            "Example: randomize_set(set[str], max_attempts=50)",
        ),
        context="Validation of 'max_attempts' parameter type in randomize_set().",
        exception=TypeError,
    )