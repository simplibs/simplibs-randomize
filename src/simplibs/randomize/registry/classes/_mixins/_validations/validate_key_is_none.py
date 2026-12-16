from typing import Any
# Outers
from .....exceptions import RandomizeError


def validate_key_is_none(
    key: Any,
) -> None:
    """Raises an exception indicating that the registration key inserted into the randomizer registry cannot be None."""

    if key is None:

        raise RandomizeError(
            error_name="RANDOMIZE_REGISTRY_INVALID_KEY_ERROR",
            label="key",
            value=key,
            problem="The registration key cannot be None.",
            expected="A valid type or object to map a randomizer to (e.g., int, str, CustomClass).",
            how_to_fix=(
                "Ensure you pass a valid non-None type or key when adding a randomizer.",
                "Example: user_randomizers.add(str, my_custom_str_randomizer)",
            ),
            context="Validation of dictionary key registration in RandomizerBase.",
            exception=ValueError,
        )


_DESIGN_NOTES = """
# validate_key_is_none Exception Helper

## Conceptual Overview
- Type: Conditional Validation Utility.
- Purpose: Enforces that registration keys within `RandomizerBase` dictionaries are never `None`.
- Role in Architecture: Guards the registry insertion pipeline against ambiguous `None` keys that would break lookup mechanisms.

## Execution Flow & Architecture

1. **Conditional Check:** Evaluates whether the incoming `key` is `None`.
2. **Structured Raising:** If `None`, instantiates and raises a comprehensive `RandomizeError` wrapping a `ValueError` with clear usage guidelines.
"""