# Outers
from ......exceptions import RandomizeError


def validate_alphabet_is_not_empty(
    alphabet: str
) -> None:
    """Validates that alphabet string is not empty."""

    if len(alphabet) > 0:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_STR_EMPTY_ALPHABET_ERROR",
        label="alphabet",
        value=alphabet,
        problem="The alphabet string cannot be empty.",
        expected="A string containing at least one character.",
        how_to_fix=(
            "Provide a non-empty string of allowed characters for alphabet.",
            "Example: alphabet=string.ascii_letters",
        ),
        context="Validation of 'alphabet' content in randomize_str().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_alphabet_is_not_empty Exception Helper

## Conceptual Overview
- Type: Conditional Range / Content Validation Utility.
- Purpose: Enforces that `alphabet` contains at least one character (`len(alphabet) > 0`) in `randomize_str()`.
- Role in Architecture: Guards string generation pools against empty sets that would prevent character sampling.

## Execution Flow & Architecture

1. **Length Check:** Evaluates whether `len(alphabet) > 0`. Returns silently if valid.
2. **Structured Raising:** If empty, raises a `RandomizeError` wrapping a `ValueError` with clear guidance.
"""