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
        error_name="INVALID TARGET TYPE",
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
