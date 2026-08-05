from typing import Any
# Outers
from ....exceptions import RandomizeError
from ....dictionaries import GLOBAL_RANDOMIZERS


def validate_choices(
    choices: tuple[Any, ...],
) -> None:
    """Zkontroluje, zda jsou všechny předané candidate typy registrovány v GLOBAL_RANDOMIZERS."""
    if not choices:
        return

    unknown_types = tuple(
        item
        for item in choices
        if item not in GLOBAL_RANDOMIZERS
    )

    if unknown_types:
        raise RandomizeError(
            error_name="UNSUPPORTED CHOICE TYPES",
            label="choices",
            value=unknown_types,
            problem=f"The following candidate types do not have registered randomizers in global scope: {unknown_types!r}.",
            expected="Registered types (built-in defaults, USER_RANDOMIZERS, or SUBCLASSES_RANDOMIZERS).",
            how_to_fix=(
                "If these are valid local types or custom instances, disable global validation by passing 'validate=False'.",
                "Example: randomize_any(MyLocalType, validate=False)",
                "Alternatively, register a randomizer globally via USER_RANDOMIZERS.add(MyLocalType, my_randomizer).",
            ),
            context="Validation of candidate types against GLOBAL_RANDOMIZERS in randomize_any().",
            exception=TypeError,
        )