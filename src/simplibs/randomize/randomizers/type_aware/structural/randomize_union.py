import random
from typing import Any, get_origin, get_args, Union
from types import UnionType
# Outers
from ....get_randomizer import get_randomizer
from ....tools.value_type_name import value_type_name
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
    Generate a random value based on a union type.

    Args:
        union_type: Union type.
        none_probability: Probability of returning None when None is included.

    Returns:
        Randomly generated value from one of the union variants, or None.
    """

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
