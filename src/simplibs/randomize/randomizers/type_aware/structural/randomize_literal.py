import random
from typing import Any, get_origin, get_args, Literal
# Outers
from ....tools.decorator import value_type_name
# Inners
from ._validations.literal import (
    validate_literal_type_is_literal,
    validate_literal_type_has_values,
)


@value_type_name("literal_type")
def randomize_literal(
    literal_type: Any,
) -> Any:
    """
    Generates a random value based on a parameterized Literal type hint.

    Args:
        literal_type: Parameterized Literal type hint (e.g., Literal["red", "green", "blue"] or Literal[1, 2, 3]).
            The bare Literal defines no values and is rejected.

    Returns:
        Randomly selected literal value from the specified choices.
    """

    # 1. Validations
    if not (
        get_origin(literal_type) is Literal
        and len(get_args(literal_type)) >= 1
    ):
        validate_literal_type_is_literal(literal_type)
        validate_literal_type_has_values(literal_type)

    # 2. Allowed values
    allowed_values = get_args(literal_type)

    # 3. Selection
    return random.choice(allowed_values)


_DESIGN_NOTES = """
# randomize_literal

## Conceptual Overview
- Type: `Literal[v1, v2, ...]`.
- Purpose: Selects one of the values listed in a Literal type hint.
- Use Case: Used for generating mock values restricted to a fixed set (modes, flags, codes).

## Purpose & Architecture
`randomize_literal` is a type-aware structural randomizer decorated with `@value_type_name("literal_type")`,
so `randomize(Literal["a", "b"])` binds the type into `literal_type` automatically.

## Design & Implementation Details
- Required Parameter: `literal_type` has no default. A default could only be the bare `Literal`, which lists
  no values and cannot produce one.
- No Silent Fallback: The bare `Literal` and `Any` are not special-cased any more. They reach the validations and
  raise (`RANDOMIZE_LITERAL_EMPTY_ERROR`, `RANDOMIZE_TYPE_ORIGIN_ERROR`), because returning `None` instead of a listed value would put
  wrong data into a result without any error.
- Fast-path Validation: Verifies the `Literal` origin and at least one value.
- Selection: One of `get_args(literal_type)` is drawn with `random.choice`. The value is returned as it is, not generated.

## Default Values & Edge Cases
- Inside collections: `list[Literal["a", "b"]]` works, because the collections call `randomize(...)`, which binds the type.
"""
