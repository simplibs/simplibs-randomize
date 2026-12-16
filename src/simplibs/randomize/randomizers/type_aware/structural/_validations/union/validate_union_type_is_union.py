from typing import Any, get_origin, Union
from types import UnionType
# Outers
from ......exceptions import RandomizeError


def validate_union_type_is_union(
    union_type: Any
) -> None:
    """Validates that union_type is a Union type."""

    origin = get_origin(union_type)
    if origin is UnionType or origin is Union or union_type is Union:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
        label="union_type",
        value=union_type,
        problem="The union_type is not a Union type.",
        expected="A Union type such as int | str.",
        how_to_fix=(
            "Ensure that you pass a Union type.",
            "Example: randomize_union(int | str)",
        ),
        context="Validation of union_type origin in randomize_union().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_union_type_is_union Exception Helper

## Conceptual Overview
- Type: Conditional Type Origin Validation Utility.
- Purpose: Enforces that `union_type` resolves to a `UnionType` origin in `randomize_union()`.
- Role in Architecture: Guards union generation configurations against unsupported or non-union type hints.

## Execution Flow & Architecture

1. **Origin Check:** Uses `get_origin(union_type) is UnionType` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the origin is not `UnionType`, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""