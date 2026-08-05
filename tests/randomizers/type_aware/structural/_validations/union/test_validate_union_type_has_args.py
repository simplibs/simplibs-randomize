from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_union_type_has_args(
    union_type: Any
) -> None:
    """Validates that union_type defines at least one type argument."""

    if len(get_args(union_type)) >= 1:
        return

    raise RandomizeError(
        error_name="EMPTY UNION",
        label="union_type",
        value=union_type,
        problem="The union_type does not define any type arguments.",
        expected="A Union with at least one type.",
        how_to_fix=(
            "Provide a Union type with one or more types.",
            "Example: int | str",
        ),
        context="Validation of union_type argument count in randomize_union().",
        exception=ValueError,
    )
