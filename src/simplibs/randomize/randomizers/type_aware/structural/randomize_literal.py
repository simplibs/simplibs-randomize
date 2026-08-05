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
    literal_type: Any = Literal,
) -> Any:
    """
    Generates a random value based on a parameterized Literal type hint.

    Parameters:
        literal_type (Any, optional):
            Parameterized Literal type hint (e.g., Literal["red", "green", "blue"] or Literal[1, 2, 3]).
            Defaults to Literal.

    Returns:
        Any:
            Randomly selected literal value from the specified choices.
    """

    # 1. Fallback pro nezadaný / obecný Literal
    if literal_type in (Literal, Any):
        return None

    # 2. Validations
    if not (
        get_origin(literal_type) is Literal
        and len(get_args(literal_type)) >= 1
    ):
        validate_literal_type_is_literal(literal_type)
        validate_literal_type_has_values(literal_type)

    # 3. Allowed values
    allowed_values = get_args(literal_type)

    # 4. Selection
    return random.choice(allowed_values)


_DESIGN_NOTES = """
# randomize_literal

## Conceptual Overview
- Type: `typing.Literal[...]` (Literal Enumerated Constant Values).
- Purpose: Restricts values strictly to a fixed set of specific literal values (strings, integers, booleans, enums).
- Use Case: Used for field values limited to exact constant values (e.g., HTTP status codes, mode flags, string constants).

## Purpose & Architecture
`randomize_literal` is a structural type-aware randomizer decorated with `@value_type_name("literal_type")`. 
It inspects `Literal` type hints, extracts the allowed constant values via `get_args`, and selects one uniformly at random.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("literal_type")`, enabling `randomize()` to pass the target `Literal` 
  type hint automatically into `literal_type`.
- Unbound Fallback: If unparameterized generic `Literal` or `Any` is passed, returns `None` safely.
- Fast-path Validation: Verifies that `literal_type` has `Literal` origin and contains at least 1 literal value argument. 
  Invokes explicit validators if boundary conditions fail.
- Selection Engine: Extracts `allowed_values = get_args(literal_type)` and returns a uniform choice using `random.choice()`.

## Default Values & Edge Cases
- Default: `literal_type = Literal`.
- Single-Value Literal (e.g., `Literal["active"]`): Always returns the single allowed value.
- Mixed-Type Literals (e.g., `Literal["auto", 1, True]`): Correctly supports heterogeneously typed literal values.
"""