import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.value_type_name import value_type_name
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
    Generate a random list based on a parameterized list type.

    Args:
        list_type: Optional list type definition.
        min_length: Minimum number of items.
        max_length: Maximum number of items.

    Returns:
        List with randomly generated items.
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
