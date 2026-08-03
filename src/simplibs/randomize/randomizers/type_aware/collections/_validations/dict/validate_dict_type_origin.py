from typing import Any, get_origin
# Outers
from ......exceptions import RandomizeError


def validate_dict_type_origin(
    dict_type: Any
) -> None:
    """Validates that dict_type has dict as its origin."""

    if get_origin(dict_type) is dict:
        return

    raise RandomizeError(
        error_name="INVALID TARGET TYPE",
        label="dict_type",
        value=dict_type,
        problem="The dict_type origin is not 'dict'.",
        expected="A parameterized dict type such as dict[str, int].",
        how_to_fix=(
            "Ensure that you pass a parameterized dict type.",
            "Example: randomize_dict(dict[str, int])",
        ),
        context="Validation of dict_type origin in randomize_dict().",
        exception=TypeError,
    )
