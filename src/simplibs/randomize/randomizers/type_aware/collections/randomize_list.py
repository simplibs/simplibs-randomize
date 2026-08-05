import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.decorator import value_type_name
# Inners
from ._validations.list import (
    validate_list_type_origin,
    validate_list_type_args_len,
)
from ._validations.common import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


@value_type_name("list_type")
def randomize_list(
    list_type: Any = list,
    *,
    min_length: int = 1,
    max_length: int = 5,
) -> list[Any]:
    """
    Generates a random list based on a parameterized list type hint.

    Parameters:
        list_type (Any, optional):
            Parameterized list type hint (e.g., list[int] or list[str]).
            If bare list is passed, defaults to list[str].
            Defaults to list.
        min_length (int, optional):
            Minimum allowable number of items in the generated list.
            Defaults to 1.
        max_length (int, optional):
            Maximum allowable number of items in the generated list.
            Defaults to 5.

    Returns:
        list[Any]:
            List populated with randomly generated items matching the specified type.
    """

    # 1. Doplnění defaultu
    _list_type = list[str] if list_type is list else list_type

    # 2. Validations
    if not (
        get_origin(_list_type) is list
        and len(get_args(_list_type)) == 1
        and type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_list_type_origin(_list_type)
        validate_list_type_args_len(_list_type)
        func_name = "randomize_list"
        validate_min_length_is_int(min_length, func_name)
        validate_max_length_is_int(max_length, func_name)
        validate_min_length_is_non_negative(min_length, func_name)
        validate_max_length_is_non_negative(max_length, func_name)
        validate_min_length_le_max_length(min_length, max_length, func_name)

    # 3. Type processing
    (item_type,) = get_args(_list_type)

    # 4. Randomizer
    item_randomize = get_randomizer(item_type)

    # 5. Length
    length = random.randint(min_length, max_length)

    # 6. Calculation
    return [
        item_randomize()
        for _ in range(length)
    ]


_DESIGN_NOTES = """
# randomize_list

## Conceptual Overview
- Type: `list[T]` (Homogeneous Variable-Length List).
- Purpose: Represents a mutable ordered sequence of elements conforming to a given type hint.
- Use Case: Used for generating collections of mock entities, bulk payloads, 
  database record batches, and series of dynamic inputs.

## Purpose & Architecture
`randomize_list` is a type-aware collective randomizer decorated with `@value_type_name("list_type")`. 
It inspects generic list type hints, extracts the element type, obtains the corresponding 
randomizer via `get_randomizer`, and builds a Python `list`.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("list_type")`, allowing `randomize()` 
  to inject `value_type` into `list_type` automatically.
- Default Type Fallback: If bare `list` is provided, automatically defaults to `list[str]`.
- Fast-path Validation: Ensures `_list_type` has `list` origin with exactly 1 type argument, 
  and validates that length bounds are non-negative integers satisfying `min_length <= max_length`.
- Dynamic Resolution: Unpacks `(item_type,) = get_args(_list_type)`, retrieves the randomizer 
  function using `get_randomizer(item_type)`, and generates elements via list comprehension.

## Default Values & Edge Cases
- Default: `list_type = list` (resolved to `list[str]`), `min_length = 1`, `max_length = 5`.
- Zero Length (`min_length = 0`, `max_length = 0`): Returns an empty list `[]`.
- Unparameterized Type Hint: Unparameterized `list` cleanly defaults to `list[str]`.
"""