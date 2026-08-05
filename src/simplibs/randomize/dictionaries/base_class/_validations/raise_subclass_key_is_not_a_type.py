from typing import Any
# Outers
from ....exceptions import RandomizeError


def raise_subclass_key_is_not_a_type(
    key: Any,
) -> None:
    """Raises an exception indicating that the key passed to the Subclass Registry is not a valid class."""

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


_DESIGN_NOTES = """
# raise_subclass_key_is_not_a_type Exception Helper

## Conceptual Overview
- Type: Conditional Validation Utility.
- Purpose: Enforces that any key registered within `SubclassRandomizers` is a valid Python class/type object.
- Role in Architecture: Guards the subclass registration pipeline against non-class keys that would break subsequent `issubclass()` dynamic inheritance checks.

## Execution Flow & Architecture

1. **Type Inspection:** Extracts the runtime type name of the invalid registration key.
2. **Structured Raising:** Instantiates and raises a comprehensive `RandomizeError` wrapping a `TypeError` with explicit correction instructions.
"""