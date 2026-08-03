from typing import Any
# Outers
from ....exceptions import RandomizeError


def validate_key_is_none(
    key: Any,
) -> None:
    """Vyvolá výjimku oznamující, že klíč vkládaný do registru randomizérů nesmí být None."""

    if key is None:

        raise RandomizeError(
            error_name="INVALID REGISTRATION KEY",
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