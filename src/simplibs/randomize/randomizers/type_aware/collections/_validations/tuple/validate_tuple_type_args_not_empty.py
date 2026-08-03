from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_tuple_type_args_not_empty(
    tuple_type: Any
) -> None:
    """Validates that tuple_type defines at least one type argument."""

    if len(get_args(tuple_type)) >= 1:
        return

    raise RandomizeError(
        error_name="INVALID TYPE ARGUMENTS",
        label="tuple_type",
        value=tuple_type,
        problem="The tuple_type does not define any type arguments.",
        expected="A tuple type with at least one argument.",
        how_to_fix=(
            "Provide a tuple type with one or more arguments.",
            "Example: tuple[str]",
            "Example: tuple[int, float, str]",
        ),
        context="Validation of tuple_type argument count in randomize_tuple().",
        exception=TypeError,
    )
