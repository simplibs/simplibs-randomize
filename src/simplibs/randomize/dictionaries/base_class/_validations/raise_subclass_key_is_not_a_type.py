from typing import Any
# Outers
from ....exceptions import RandomizeError


def raise_subclass_key_is_not_a_type(
    key: Any,
) -> None:
    """Vyvolá výjimku oznamující, že klíč předaný do SubclassRegistru není platnou třídou."""

    key_type_name = type(key).__name__

    raise RandomizeError(
        error_name="INVALID_SUBCLASS_KEY",
        exception=TypeError,
        label="key",
        value=key,
        problem=(
            "The registered key for subclass matching is not a type/class object.",
            f"Received an instance of '{key_type_name}' instead of a valid type class.",
        ),
        expected="A valid Python class object (e.g., BaseModel, CustomClass, Enum).",
        context=(
            f"Received key: {key!r}",
            f"Received key type: {key_type_name}",
            "Target registry: SUBCLASSES_RANDOMIZERS",
        ),
        how_to_fix=(
            "Ensure you pass the class itself, not an instance or string label.",
            "Example of correct usage: SUBCLASSES_RANDOMIZERS.add(MyBaseClass, my_generator)",
            "Example of incorrect usage: SUBCLASSES_RANDOMIZERS.add(MyBaseClass(), my_generator)",
        ),
    )