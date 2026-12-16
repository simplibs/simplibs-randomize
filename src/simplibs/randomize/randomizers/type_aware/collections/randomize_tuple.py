import random
from typing import Any, Tuple, get_origin, get_args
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
from ._validations.tuple import (
    validate_tuple_fixed_shape_has_no_lengths,
    validate_tuple_type_origin,
)


@value_type_name("tuple_type")
def randomize_tuple(
    tuple_type: Any = tuple,
    *,
    min_length: int | None = None,
    max_length: int | None = None,
) -> tuple[Any, ...]:
    """
    Generates a random tuple based on a parameterized tuple type hint.

    Two shapes are supported:
    - Variable length, tuple[T, ...]: any number of items of type T.
    - Fixed shape, tuple[A, B, C]: exactly one item of each listed type, in order.
      tuple[()] gives the empty tuple.

    Args:
        tuple_type: Parameterized tuple type hint (e.g., tuple[int, ...] or tuple[int, str]).
            If bare tuple is passed, defaults to tuple[str, ...].
            Defaults to tuple.
        min_length: Minimum allowable number of items. Only for tuple[T, ...].
            None means 1. Must stay None for a fixed shape.
            Defaults to None.
        max_length: Maximum allowable number of items. Only for tuple[T, ...].
            None means 5. Must stay None for a fixed shape.
            Defaults to None.

    Returns:
        Tuple populated with randomly generated items matching the specified type.
    """
    from ....randomize import randomize

    # 1. Default fill-in
    _tuple_type = tuple[str, ...] if tuple_type in (tuple, Tuple) else tuple_type

    # 2. Shape
    type_args = get_args(_tuple_type)
    is_variable_length = len(type_args) == 2 and type_args[1] is Ellipsis

    # 3. Length defaults (variable length only)
    _min_length = 1 if is_variable_length and min_length is None else min_length
    _max_length = 5 if is_variable_length and max_length is None else max_length

    # 4. Validations
    if not (
        get_origin(_tuple_type) is tuple
        and (
            (
                is_variable_length
                and type(_min_length) is int
                and type(_max_length) is int
                and _min_length >= 0
                and _max_length >= 0
                and _min_length <= _max_length
            )
            or (
                not is_variable_length
                and _min_length is None
                and _max_length is None
            )
        )
    ):
        validate_tuple_type_origin(_tuple_type)
        if is_variable_length:
            validate_min_length_is_int(_min_length, "tuple")
            validate_max_length_is_int(_max_length, "tuple")
            validate_min_length_is_non_negative(_min_length, "tuple")
            validate_max_length_is_non_negative(_max_length, "tuple")
            validate_min_length_le_max_length(_min_length, _max_length, "tuple")
        else:
            validate_tuple_fixed_shape_has_no_lengths(_tuple_type, _min_length, _max_length)

    # 5. Item types
    item_types = (
        (type_args[0],) if is_variable_length
        else type_args
    )

    # 6. Item type check
    for item_type in item_types:
        validate_item_type_has_randomizer(item_type)

    # 7. Fixed shape
    if not is_variable_length:
        return tuple(randomize(item_type) for item_type in item_types)

    # 8. Variable length
    length = random.randint(_min_length, _max_length)

    return tuple(
        randomize(item_types[0])
        for _ in range(length)
    )


_DESIGN_NOTES = """
# randomize_tuple

## Conceptual Overview
- Type: `tuple[T, ...]` (Homogeneous Variable-Length Tuple) and `tuple[A, B, C]` (Fixed-Shape Tuple).
- Purpose: Represents an immutable sequence of elements adhering to a specified type hint.
- Use Case: Used for generating mock immutable sequence data, coordinate pairs,
  data records, and function positional return values.

## Purpose & Architecture
`randomize_tuple` is a type-aware collective randomizer decorated with `@value_type_name("tuple_type")`.
It inspects generic type hints, decides the shape and builds the tuple from items produced by the public
`randomize()` orchestrator.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("tuple_type")`, allowing the central
  `randomize()` orchestrator to automatically bind the target type into `tuple_type`.
- Default Type Fallback: Unparameterized `tuple` and `typing.Tuple` are resolved to `tuple[str, ...]`.
  `typing.Tuple` is handled explicitly because its bare form has no type arguments, exactly like `tuple[()]`.
- Shape Detection: `tuple[T, ...]` is recognised by two type arguments where the second is `Ellipsis`.
  Every other parameterized tuple is a fixed shape, including `tuple[int]` (one item) and `tuple[()]` (no items).
- Length Parameters: `min_length` and `max_length` default to `None`. For `tuple[T, ...]` this means 1 and 5.
  For a fixed shape they must stay `None`; `validate_tuple_fixed_shape_has_no_lengths` rejects anything else,
  because silently ignoring them would hide a mistake.
- Fast-path Validation: Verifies the `tuple` origin and, depending on the shape, either valid length bounds
  (non-negative integers with `min_length <= max_length`) or unset bounds.
- Item Type Check: `validate_item_type_has_randomizer` runs for every distinct item type on every call.
- Item Generation: Items are produced by `randomize(item_type)`, so nested generics keep their type arguments
  (`tuple[list[int], ...]`, `tuple[int, dict[str, int]]`).
- Lazy Import: `randomize` is imported inside the function (circular dependency through the registry).

## Default Values & Edge Cases
- Default: `tuple_type = tuple` (resolved to `tuple[str, ...]`), `min_length = None` (1), `max_length = None` (5).
- Fixed Shape: `tuple[int, str]` always returns exactly two items, an `int` and a `str`.
- Empty Tuple: `tuple[()]` returns `()`. For `tuple[T, ...]`, `min_length = 0` and `max_length = 0` also returns `()`.
- Unsupported Shapes: Unpacked variadic forms such as `tuple[int, *tuple[str, ...]]` are not recognised as
  variable length; their `Unpack` argument is reported as `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`.
"""
