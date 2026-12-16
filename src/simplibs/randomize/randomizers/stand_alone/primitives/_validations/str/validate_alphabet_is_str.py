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
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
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


_DESIGN_NOTES = """
# validate_alphabet_is_str Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `alphabet` is strictly a Python `str` type in `randomize_str()`.
- Role in Architecture: Guards string generation configurations against non-string character pools.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(alphabet) is str` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""