import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.decorator import value_type_name
# Inners
from ._validations.tuple import (
    validate_tuple_type_origin,
    validate_tuple_type_args_not_empty,
)
from ._validations.common import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


@value_type_name("tuple_type")
def randomize_tuple(
    tuple_type: Any = tuple,
    *,
    min_length: int = 1,
    max_length: int = 5,
) -> tuple[Any, ...]:
    """
    Generates a random tuple based on a parameterized tuple type hint.

    Parameters:
        tuple_type (Any, optional):
            Parameterized tuple type hint (e.g., tuple[int, ...] or tuple[str, ...]).
            If bare tuple is passed, defaults to tuple[str, ...].
            Defaults to tuple.
        min_length (int, optional):
            Minimum allowable number of items in the generated tuple.
            Defaults to 1.
        max_length (int, optional):
            Maximum allowable number of items in the generated tuple.
            Defaults to 5.

    Returns:
        tuple[Any, ...]:
            Tuple populated with randomly generated items matching the specified type.
    """

    # 1. Doplnění defaultu
    _tuple_type = tuple[str, ...] if tuple_type is tuple else tuple_type

    # 2. Validations
    if not (
        get_origin(_tuple_type) is tuple
        and len(get_args(_tuple_type)) >= 1
        and type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_tuple_type_origin(_tuple_type)
        validate_tuple_type_args_not_empty(_tuple_type)
        func_name = "randomize_tuple"
        validate_min_length_is_int(min_length, func_name)
        validate_max_length_is_int(max_length, func_name)
        validate_min_length_is_non_negative(min_length, func_name)
        validate_max_length_is_non_negative(max_length, func_name)
        validate_min_length_le_max_length(min_length, max_length, func_name)

    # 3. Type processing
    args = get_args(_tuple_type)
    item_type = args[0]

    # 4. Randomizer
    item_randomize = get_randomizer(item_type)

    # 5. Length
    length = random.randint(min_length, max_length)

    # 6. Calculation
    return tuple(
        item_randomize()
        for _ in range(length)
    )


_DESIGN_NOTES = """
# randomize_tuple

## Conceptual Overview
- Type: `tuple[T, ...]` (Homogeneous Variable-Length Tuple).
- Purpose: Represents an immutable sequence of elements adhering to a specified type hint.
- Use Case: Used for generating mock immutable sequence data, coordinate pairs, 
  data records, and function positional return values.

## Purpose & Architecture
`randomize_tuple` is a type-aware collective randomizer decorated with `@value_type_name("tuple_type")`. 
It inspects generic type hints to extract the inner item type, resolves its associated randomizer 
via `get_randomizer`, and yields an immutable `tuple` of random length.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("tuple_type")`, allowing the central 
  `randomize()` orchestrator to automatically bind the target type into `tuple_type`.
- Default Type Fallback: If unparameterized `tuple` is passed, automatically defaults to `tuple[str, ...]`.
- Fast-path Validation: Verifies that `_tuple_type` has `tuple` origin, contains at least one 
  type argument, and length boundaries are non-negative integers satisfying `min_length <= max_length`.
- Dynamic Resolution: Extracts `item_type = get_args(_tuple_type)[0]`, retrieves its generator function 
  via `get_randomizer(item_type)`, and constructs the resulting tuple using a generator expression.

## Default Values & Edge Cases
- Default: `tuple_type = tuple` (resolved to `tuple[str, ...]`), `min_length = 1`, `max_length = 5`.
- Zero Length (`min_length = 0`, `max_length = 0`): Returns an empty tuple `()`.
- Unparameterized Type Hint: Unparameterized `tuple` cleanly defaults to homogeneous strings.
"""