from typing import Any, get_origin
from types import UnionType
# Outers
from ......exceptions import RandomizeError


def validate_union_type_is_union(
    union_type: Any
) -> None:
    """Validates that union_type is a Union type."""

    if get_origin(union_type) is UnionType:
        return

    raise RandomizeError(
        error_name="INVALID TARGET TYPE",
        label="union_type",
        value=union_type,
        problem="The union_type is not a Union type.",
        expected="A Union type such as int | str.",
        how_to_fix=(
            "Ensure that you pass a Union type.",
            "Example: randomize_union(int | str)",
        ),
        context="Validation of union_type origin in randomize_union().",
        exception=TypeError,
    )
