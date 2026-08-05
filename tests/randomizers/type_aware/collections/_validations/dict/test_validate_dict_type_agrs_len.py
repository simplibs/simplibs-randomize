from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_dict_type_agrs_len(
    dict_type: Any
) -> None:
    """Validates that dict_type has exactly two type arguments."""

    if len(get_args(dict_type)) == 2:
        return

    raise RandomizeError(
        error_name="INVALID TYPE ARGUMENTS",
        label="dict_type",
        value=dict_type,
        problem="The dict_type does not define exactly two type arguments.",
        expected="A dict type with two arguments (key_type, value_type).",
        how_to_fix=(
            "Provide a dict type with exactly two arguments.",
            "Example: dict[str, int]",
        ),
        context="Validation of dict_type argument length in randomize_dict().",
        exception=TypeError,
    )
