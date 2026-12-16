from typing import Any, get_origin, Literal
# Outers
from ......exceptions import RandomizeError


def validate_literal_type_is_literal(
    literal_type: Any
) -> None:
    """Validates that literal_type is a Literal type."""

    if literal_type is Literal or get_origin(literal_type) is Literal:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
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


_DESIGN_NOTES = """
# validate_literal_type_is_literal Exception Helper

## Conceptual Overview
- Type: Conditional Type Origin Validation Utility.
- Purpose: Enforces that `literal_type` resolves to a `Literal` origin in `randomize_literal()`.
- Role in Architecture: Guards literal generation configurations against unsupported or non-literal type hints.

## Execution Flow & Architecture

1. **Origin Check:** Uses `get_origin(literal_type) is Literal` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the origin is not `Literal`, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""