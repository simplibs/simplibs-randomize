from typing import Any, get_origin, Tuple
# Outers
from ......exceptions import RandomizeError


def validate_tuple_type_origin(
    tuple_type: Any
) -> None:
    """Validates that tuple_type has tuple as its origin."""

    if get_origin(tuple_type) is tuple or tuple_type in (tuple, Tuple):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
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


_DESIGN_NOTES = """
# validate_tuple_type_origin Exception Helper

## Conceptual Overview
- Type: Conditional Type Origin Validation Utility.
- Purpose: Enforces that `tuple_type` resolves to a Python `tuple` origin in `randomize_tuple()`.
- Role in Architecture: Guards tuple generation configurations against unsupported or non-tuple type hints.

## Execution Flow & Architecture

1. **Origin Check:** Uses `get_origin(tuple_type) is tuple` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the origin is not `tuple`, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""