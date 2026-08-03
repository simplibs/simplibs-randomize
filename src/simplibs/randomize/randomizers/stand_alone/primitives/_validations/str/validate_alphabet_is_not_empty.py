# Outers
from ......exceptions import RandomizeError


def validate_alphabet_is_not_empty(
    alphabet: str
) -> None:
    """Validates that alphabet string is not empty."""

    if len(alphabet) > 0:
        return

    raise RandomizeError(
        error_name="EMPTY ALPHABET",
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