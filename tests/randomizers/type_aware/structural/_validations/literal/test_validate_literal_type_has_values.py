from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_literal_type_has_values(
    literal_type: Any
) -> None:
    """Validates that literal_type defines at least one value."""

    if len(get_args(literal_type)) >= 1:
        return

    raise RandomizeError(
        error_name="EMPTY LITERAL",
        label="literal_type",
        value=literal_type,
        problem="The literal_type does not define any values.",
        expected="A Literal with at least one value.",
        how_to_fix=(
            "Provide a Literal type with one or more values.",
            "Example: Literal[1]",
            "Example: Literal['A', 'B']",
        ),
        context="Validation of literal_type value count in randomize_literal().",
        exception=ValueError,
    )
