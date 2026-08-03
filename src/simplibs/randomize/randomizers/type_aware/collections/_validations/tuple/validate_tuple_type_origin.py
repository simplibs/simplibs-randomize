from typing import Any, get_origin
# Outers
from ......exceptions import RandomizeError


def validate_tuple_type_origin(
    tuple_type: Any
) -> None:
    """Validates that tuple_type has tuple as its origin."""

    if get_origin(tuple_type) is tuple:
        return

    raise RandomizeError(
        error_name="INVALID TARGET TYPE",
        label="tuple_type",
        value=tuple_type,
        problem="The tuple_type origin is not 'tuple'.",
        expected="A parameterized tuple type such as tuple[str, int].",
        how_to_fix=(
            "Ensure that you pass a parameterized tuple type.",
            "Example: randomize_tuple(tuple[str, int])",
        ),
        context="Validation of tuple_type origin in randomize_tuple().",
        exception=TypeError,
    )
