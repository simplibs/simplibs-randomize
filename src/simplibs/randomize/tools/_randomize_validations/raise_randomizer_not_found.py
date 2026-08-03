from typing import Any
# Outers
from ...exceptions import RandomizeError


def raise_randomizer_not_found(
    value_type: Any,
    *,
    local: bool = False
) -> None:
    """Vyvolá výjimku oznamující, že pro zadaný typ nebyl nalezen žádný randomizér."""

    type_name = getattr(value_type, "__name__", str(value_type))

    raise RandomizeError(
        error_name="RANDOMIZER_NOT_FOUND",
        exception=KeyError,
        label="value_type",
        value=value_type,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {value_type!r}",
            f"Lookup scope: {'LOCAL_RANDOMIZERS ' if local else ''}"
            f"GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS, USER_RANDOMIZERS",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            f"{'USER_RANDOMIZERS' if not local else 'local_randomizer'}.add({type_name}, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),
    )