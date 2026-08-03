import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.value_type_name import value_type_name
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
    Generate a random tuple based on a parameterized tuple type.

    Args:
        tuple_type: Optional tuple type definition.
        min_length: Minimum number of items.
        max_length: Maximum number of items.

    Returns:
        Tuple with randomly generated values.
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
