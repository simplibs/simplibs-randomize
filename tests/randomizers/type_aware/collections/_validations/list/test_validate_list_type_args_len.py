from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_list_type_args_len(
    list_type: Any
) -> None:
    """Validates that list_type has exactly one type argument."""

    if len(get_args(list_type)) == 1:
        return

    raise RandomizeError(
        error_name="INVALID TYPE ARGUMENTS",
        label="list_type",
        value=list_type,
        problem="The list_type does not define exactly one type argument.",
        expected="A list type with one argument (item_type).",
        how_to_fix=(
            "Provide a list type with exactly one argument.",
            "Example: list[str]",
        ),
        context="Validation of list_type argument length in randomize_list().",
        exception=TypeError,
    )
