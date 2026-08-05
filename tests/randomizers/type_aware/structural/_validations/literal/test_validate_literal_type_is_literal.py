from typing import Any, get_origin, Literal
# Outers
from ......exceptions import RandomizeError


def validate_literal_type_is_literal(
    literal_type: Any
) -> None:
    """Validates that literal_type is a Literal type."""

    if get_origin(literal_type) is Literal:
        return

    raise RandomizeError(
        error_name="INVALID TARGET TYPE",
        label="literal_type",
        value=literal_type,
        problem="The literal_type is not a Literal type.",
        expected="A Literal type such as Literal[1, 2, 3].",
        how_to_fix=(
            "Ensure that you pass a Literal type.",
            "Example: randomize_literal(Literal['A', 'B'])",
        ),
        context="Validation of literal_type origin in randomize_literal().",
        exception=TypeError,
    )
