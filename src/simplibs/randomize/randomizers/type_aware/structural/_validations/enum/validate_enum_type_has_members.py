from enum import Enum
# Outers
from ......exceptions import RandomizeError


def validate_enum_type_has_members(
    enum_type: type[Enum]
) -> None:
    """Validates that enum_type defines at least one member."""

    if len(list(enum_type)) >= 1:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_ENUM_EMPTY_ERROR",
        label="enum_type",
        value=enum_type,
        problem="The enum_type does not define any members.",
        expected="An Enum with at least one member.",
        how_to_fix=(
            "Pass a concrete Enum subclass, not the base class Enum, which has no members.",
            "Add at least one member to the Enum.",
            "Example:",
            "    class Color(Enum):",
            "        RED = 1",
        ),
        context="Validation of enum_type member count in randomize_enum().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_enum_type_has_members Exception Helper

## Conceptual Overview
- Type: Conditional Member Count Validation Utility.
- Purpose: Enforces that an `Enum` class contains at least one member in `randomize_enum()`.
- Role in Architecture: Guards enum generation configurations against empty enumeration definitions.

## Execution Flow & Architecture

1. **Member Count Check:** Uses `len(list(enum_type)) >= 1` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the Enum is empty, raises a `RandomizeError` wrapping a `ValueError` with clear declaration examples.
"""