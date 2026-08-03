from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_enum_type_is_class(
    enum_type: Any
) -> None:
    """Validates that enum_type is a class."""

    if isinstance(enum_type, type):
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="enum_type",
        value=enum_type,
        problem="The enum_type parameter is not a class.",
        expected="An Enum class.",
        how_to_fix=(
            "Pass an Enum class instead of an instance or other object.",
            "Example: randomize_enum(Color)",
        ),
        context="Validation of enum_type class requirement in randomize_enum().",
        exception=TypeError,
    )
