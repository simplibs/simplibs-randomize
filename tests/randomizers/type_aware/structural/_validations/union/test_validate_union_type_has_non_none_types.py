from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_union_type_has_non_none_types(
    union_type: Any
) -> None:
    """Validates that union_type contains at least one non-None type."""

    args = get_args(union_type)

    non_none_types = [
        item_type
        for item_type in args
        if item_type is not type(None)
    ]

    if len(non_none_types) >= 1:
        return

    raise RandomizeError(
        error_name="NO GENERATABLE TYPES",
        label="union_type",
        value=union_type,
        problem="The union_type contains only None.",
        expected="A Union with at least one non-None type.",
        how_to_fix=(
            "Add at least one generatable type to the Union.",
            "Example: int | None",
        ),
        context="Validation of union_type generatable types in randomize_union().",
        exception=ValueError,
    )
