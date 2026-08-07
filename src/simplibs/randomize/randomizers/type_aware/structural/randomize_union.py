import random
from typing import Any, get_origin, get_args, Union
from types import UnionType
# Outers
from ....tools.decorator import value_type_name
# Inners
from ._validations.union import (
    validate_union_type_is_union,
    validate_union_type_has_args,
    validate_union_type_has_non_none_types,
    validate_none_probability_is_float,
    validate_none_probability_in_range,
)


@value_type_name("union_type")
def randomize_union(
    union_type: Any = UnionType,
    *,
    none_probability: float = 0.3,
) -> Any:
    """
    Generates a random value based on a Union type hint (e.g., Union[int, str] or int | str | None).

    Parameters:
        union_type (Any, optional):
            Union type hint (Union[...] or A | B syntax).
            Defaults to UnionType.
        none_probability (float, optional):
            Probability of returning None when None / type(None) is included in the Union variants.
            Must be between 0.0 and 1.0. Defaults to 0.3.

    Returns:
        Any:
            Randomly generated value matching one of the union variants, or None.
    """
    from ....get_randomizer import get_randomizer

    # 1. Fallback pro nezadaný / obecný UnionType
    if union_type in (UnionType, Union, Any):
        return None

    # 2. Validations
    if not (
        get_origin(union_type) is UnionType
        and len(get_args(union_type)) >= 1
        and type(none_probability) is float
        and 0.0 <= none_probability <= 1.0
        and any(item_type is not type(None) for item_type in get_args(union_type))
    ):
        validate_union_type_is_union(union_type)
        validate_union_type_has_args(union_type)
        validate_none_probability_is_float(none_probability)
        validate_none_probability_in_range(none_probability)
        validate_union_type_has_non_none_types(union_type)

    # 3. Type processing
    args = get_args(union_type)

    has_none = type(None) in args

    generators = [
        get_randomizer(item_type)
        for item_type in args
        if item_type is not type(None)
    ]

    # 4. None selection
    if has_none and random.random() < none_probability:
        return None

    # 5. Generator selection
    generator = random.choice(generators)

    # 6. Calculation
    return generator()


_DESIGN_NOTES = """
# randomize_union

## Conceptual Overview
- Type: `typing.Union[T1, T2, ...]` or `T1 | T2` (Union Type / Alternative Variants).
- Purpose: Represents a value that matches any one of several specified types or `None`.
- Use Case: Used for generating polymorphic values, handling optional type variants 
  (e.g., `int | None`), dynamic payloads, and multi-type property fields.

## Purpose & Architecture
`randomize_union` is a structural type-aware randomizer decorated with `@value_type_name("union_type")`. 
It inspects Union variants, isolates `NoneType` from non-null member types, probabilisticly handles nullability, 
and dispatches generator execution to `get_randomizer` for a randomly selected non-null type branch.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("union_type")`, enabling central `randomize()` 
  orchestrator to inject target union types seamlessly into `union_type`.
- Unbound Fallback: Explicitly checks if `union_type` is generic `UnionType`, `Union`, or `Any`, returning `None`.
- Nullability Handling (`none_probability`): If `type(None)` is present in `get_args(union_type)`, uses a random float 
  roll (`random.random() < none_probability`) to deterministically yield `None` with configurable probability.
- Variant Resolution: Non-null variants are resolved into randomizer callables via `get_randomizer(item_type)`. 
  One generator is chosen uniformly at random using `random.choice(generators)`.

## Default Values & Edge Cases
- Default: `union_type = UnionType`, `none_probability = 0.3`.
- Syntax Compatibility: Works with both `typing.Union[int, str]` and Python 3.10+ `int | str` union expressions.
- Pure Nullable Unions: Requires at least one non-null variant; unions consisting exclusively of `NoneType` trigger validation errors.
"""