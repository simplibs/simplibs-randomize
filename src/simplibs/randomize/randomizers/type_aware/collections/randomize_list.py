import random
from typing import Any, List, get_origin, get_args
# Outers
from ....tools.decorator import value_type_name
from ..._validations import (
    validate_item_type_has_randomizer,
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)
# Inners
from ._validations.list import (
    validate_list_type_origin,
    validate_list_type_args_len,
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

    Args:
        list_type: Parameterized list type hint (e.g., list[int] or list[str]).
            If bare list is passed, defaults to list[str].
            Defaults to list.
        min_length: Minimum allowable number of items in the generated list.
            Defaults to 1.
        max_length: Maximum allowable number of items in the generated list.
            Defaults to 5.

    Returns:
        List populated with randomly generated items matching the specified type.
    """
    from ....randomize import randomize

    # 1. Default fill-in
    _list_type = list[str] if list_type in (list, List) else list_type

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
        validate_min_length_is_int(min_length, "list")
        validate_max_length_is_int(max_length, "list")
        validate_min_length_is_non_negative(min_length, "list")
        validate_max_length_is_non_negative(max_length, "list")
        validate_min_length_le_max_length(min_length, max_length, "list")

    # 3. Type processing
    (item_type,) = get_args(_list_type)

    # 4. Item type check
    validate_item_type_has_randomizer(item_type)

    # 5. Length
    length = random.randint(min_length, max_length)

    # 6. Calculation
    return [
        randomize(item_type)
        for _ in range(length)
    ]


_DESIGN_NOTES = """
# randomize_list

## Conceptual Overview
- Type: `list[T]` (Homogeneous Variable-Length List).
- Purpose: Represents a mutable sequence of elements adhering to a specified type hint.
- Use Case: Used for generating mock sequence data, collections of records, and function return values.

## Purpose & Architecture
`randomize_list` is a type-aware collective randomizer decorated with `@value_type_name("list_type")`.
It inspects generic type hints to extract the inner item type and yields a `list` of random length
whose items are produced by the public `randomize()` orchestrator.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("list_type")`, allowing the central
  `randomize()` orchestrator to automatically bind the target type into `list_type`.
- Default Type Fallback: If unparameterized `list` (or `typing.List`) is passed, automatically defaults to `list[str]`.
- Fast-path Validation: Verifies that `_list_type` has `list` origin, contains exactly one type argument,
  and length boundaries are non-negative integers satisfying `min_length <= max_length`.
- Item Type Check: `validate_item_type_has_randomizer(item_type)` runs on every call, so an unknown item type fails
  the same way for every length, including `0`.
- Item Generation: Every item is produced by `randomize(item_type)`, not by a bare randomizer found via
  `get_randomizer`. This keeps the type arguments of nested generics (`list[list[int]]`, `list[dict[str, int]]`,
  `list[Color]`, `list[int | None]`), because `randomize()` injects the type into type-aware randomizers.
- Lazy Import: `randomize` is imported inside the function, because `randomize` itself depends on the registry
  which imports this module.

## Default Values & Edge Cases
- Default: `list_type = list` (resolved to `list[str]`), `min_length = 1`, `max_length = 5`.
- Zero Length (`min_length = 0`, `max_length = 0`): Returns an empty list `[]`.
- Unknown Item Type: Raises `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR` for the item type.
"""
