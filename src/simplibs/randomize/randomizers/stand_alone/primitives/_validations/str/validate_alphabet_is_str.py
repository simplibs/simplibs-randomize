from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_alphabet_is_str(
    alphabet: Any
) -> None:
    """Validates that alphabet is a string."""

    if type(alphabet) is str:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="alphabet",
        value=alphabet,
        problem=f"Expected a str, but received {type(alphabet).__name__}.",
        expected="A non-empty string containing characters to sample from.",
        how_to_fix=(
            "Ensure you pass a string for alphabet.",
            "Example: randomize_str(alphabet='abc123')",
        ),
        context="Validation of 'alphabet' parameter type in randomize_str().",
        exception=TypeError,
    )