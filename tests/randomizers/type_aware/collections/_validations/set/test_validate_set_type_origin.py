from typing import Any, get_origin
# Outers
from ......exceptions import RandomizeError


def validate_set_type_origin(
    set_type: Any
) -> None:
    """Validates that set_type has set as its origin."""

    if get_origin(set_type) is set:
        return

    raise RandomizeError(
        error_name="INVALID TARGET TYPE",
        label="set_type",
        value=set_type,
        problem="The set_type origin is not 'set'.",
        expected="A parameterized set type such as set[str].",
        how_to_fix=(
            "Ensure that you pass a parameterized set type.",
            "Example: randomize_set(set[str])",
        ),
        context="Validation of set_type origin in randomize_set().",
        exception=TypeError,
    )
