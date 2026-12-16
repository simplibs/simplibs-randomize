from enum import Enum
# Outers
from ......exceptions import RandomizeError


def validate_enum_type_is_enum(
    enum_type: type
) -> None:
    """Validates that enum_type is a subclass of Enum."""

    if issubclass(enum_type, Enum):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
        label="enum_type",
        value=enum_type,
        problem="The enum_type is not an Enum subclass.",
        expected="A subclass of Enum.",
        how_to_fix=(
            "Ensure that you pass an Enum class.",
            "Example: randomize_enum(Color)",
        ),
        context="Validation of enum_type Enum inheritance in randomize_enum().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_enum_type_is_enum Exception Helper

## Conceptual Overview
- Type: Conditional Inheritance Validation Utility.
- Purpose: Enforces that `enum_type` inherits from `enum.Enum` in `randomize_enum()`.
- Role in Architecture: Guards enum generation configurations against classes that are not valid enumerations.

## Execution Flow & Architecture

1. **Subclass Check:** Uses `issubclass(enum_type, Enum)` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the class is not an `Enum` subclass, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""