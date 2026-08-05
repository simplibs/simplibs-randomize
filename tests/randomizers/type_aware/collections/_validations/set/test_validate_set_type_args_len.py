from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_set_type_args_len(
    set_type: Any
) -> None:
    """Validates that set_type has exactly one type argument."""

    if len(get_args(set_type)) == 1:
        return

    raise RandomizeError(
        error_name="INVALID TYPE ARGUMENTS",
        label="set_type",
        value=set_type,
        problem="The set_type does not define exactly one type argument.",
        expected="A set type with one argument (item_type).",
        how_to_fix=(
            "Provide a set type with exactly one argument.",
            "Example: set[str]",
        ),
        context="Validation of set_type argument length in randomize_set().",
        exception=TypeError,
    )
