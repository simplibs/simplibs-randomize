import random
from typing import Any, get_origin, get_args, Union
from types import UnionType
# Outers
from ....tools.decorator import value_type_name
from ..._validations import validate_item_type_has_randomizer
# Inners
from ._validations.union import (
    validate_union_type_is_union,
    validate_union_type_has_args,
    validate_none_probability_is_numeric,
    validate_none_probability_in_range,
)


@value_type_name("union_type")
def randomize_union(
    union_type: Any,
    *,
    none_probability: float | int = 0.3,
) -> Any:
    """
    Generates a random value based on a Union type hint (e.g., Union[int, str] or int | str | None).

    Args:
        union_type: Union type hint (Union[...] or A | B syntax).
            The bare Union and UnionType define no variants and are rejected.
        none_probability: Probability of returning None when None / type(None) is included in the Union variants.
            Must be between 0 and 1 (0 never, 1 always). Defaults to 0.3.

    Returns:
        Randomly generated value matching one of the union variants, or None.
    """
    from ....randomize import randomize

    # 1. Validations
    if not (
        get_origin(union_type) in (UnionType, Union)
        and len(get_args(union_type)) >= 1
        and type(none_probability) in (float, int)
        and 0.0 <= none_probability <= 1.0
    ):
        validate_union_type_is_union(union_type)
        validate_union_type_has_args(union_type)
        validate_none_probability_is_numeric(none_probability)
        validate_none_probability_in_range(none_probability)

    # 2. Type processing
    args = get_args(union_type)

    has_none = type(None) in args

    variants = [
        item_type
        for item_type in args
        if item_type is not type(None)
    ]

    # 3. Variant type check
    for variant in variants:
        validate_item_type_has_randomizer(variant)

    # 4. None selection
    if has_none and random.random() < none_probability:
        return None

    # 5. Variant selection
    variant = random.choice(variants)

    # 6. Calculation
    return randomize(variant)


_DESIGN_NOTES = """
# randomize_union

## Conceptual Overview
- Type: `Union[A, B, ...]`, `A | B | ...` and `Optional[T]`.
- Purpose: Generates a value of one randomly chosen variant, optionally `None`.
- Use Case: Used for generating mock optional fields and fields that may hold several types.

## Purpose & Architecture
`randomize_union` is a type-aware structural randomizer decorated with `@value_type_name("union_type")`,
so `randomize(int | None)` binds the type into `union_type` automatically.

## Design & Implementation Details
- Required Parameter: `union_type` has no default. A default could only be the bare `Union` or `UnionType`,
  which define no variants.
- No Silent Fallback: The bare `Union`, `UnionType` and `Any` are not special-cased any more. They reach the
  validations and raise (`RANDOMIZE_UNION_EMPTY_ERROR`, `RANDOMIZE_TYPE_ORIGIN_ERROR`), because returning `None` instead of a value would
  put wrong data into a result without any error.
- Origin Check: Both `types.UnionType` (`int | str`) and `typing.Union` (`Union[int, str]`, `Optional[int]`) are
  accepted by the fast path. On Python 3.14 they are the same object.
- Variant Type Check: `validate_item_type_has_randomizer` runs for every non-None variant on every call, so an
  unknown variant fails the same way every time and not only when it happens to be drawn.
- None Selection: `None` is returned with probability `none_probability` when `None` is among the variants.
  `none_probability` is a `float` or an `int` (not `bool`), the same rule as `true_probability` of `randomize_bool`.
- Item Generation: The drawn variant is produced by `randomize(variant)`, so a variant that is itself a generic
  keeps its type arguments (`list[int] | None`).

## Default Values & Edge Cases
- Default: `none_probability = 0.3`.
- `none_probability = 0` never returns `None`, `none_probability = 1` always does.
- Only `None` in the Union: such a Union cannot be built (`None | None` is just `NoneType`), so it is refused as not being a Union (`RANDOMIZE_TYPE_ORIGIN_ERROR`).

## Lazy Import
- `randomize` is imported inside the function: the registry imports the randomizers, which need the orchestrator, so a top-level import would be circular.
"""
