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
        error_name="EMPTY ENUM",
        label="enum_type",
        value=enum_type,
        problem="The enum_type does not define any members.",
        expected="An Enum with at least one member.",
        how_to_fix=(
            "Add at least one member to the Enum.",
            "Example:",
            "    class Color(Enum):",
            "        RED = 1",
        ),
        context="Validation of enum_type member count in randomize_enum().",
        exception=ValueError,
    )
