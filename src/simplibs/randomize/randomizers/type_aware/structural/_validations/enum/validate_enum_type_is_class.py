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
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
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


_DESIGN_NOTES = """
# validate_enum_type_is_class Exception Helper

## Conceptual Overview
- Type: Conditional Class Type Validation Utility.
- Purpose: Enforces that `enum_type` is strictly a Python class (type) in `randomize_enum()`.
- Role in Architecture: Guards enum generation configurations against passing enum instances or invalid objects instead of classes.

## Execution Flow & Architecture

1. **Class Check:** Uses `isinstance(enum_type, type)` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If not a class, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""