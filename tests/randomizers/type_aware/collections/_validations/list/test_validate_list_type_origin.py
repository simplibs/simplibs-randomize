from typing import Any, get_origin
# Outers
from ......exceptions import RandomizeError


def validate_list_type_origin(
    list_type: Any
) -> None:
    """Validates that list_type has list as its origin."""

    if get_origin(list_type) is list:
        return

    raise RandomizeError(
        error_name="INVALID TARGET TYPE",
        label="list_type",
        value=list_type,
        problem="The list_type origin is not 'list'.",
        expected="A parameterized list type such as list[str].",
        how_to_fix=(
            "Ensure that you pass a parameterized list type.",
            "Example: randomize_list(list[str])",
        ),
        context="Validation of list_type origin in randomize_list().",
        exception=TypeError,
    )
