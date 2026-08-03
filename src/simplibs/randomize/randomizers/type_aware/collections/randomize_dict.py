import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.value_type_name import value_type_name
# Inners
from ._validations.dict import (
    validate_dict_type_origin,
    validate_dict_type_agrs_len,
)
from ._validations.common import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


@value_type_name("dict_type")
def randomize_dict(
    dict_type: Any = dict,
    *,
    min_length: int = 1,
    max_length: int = 5,
) -> dict[Any, Any]:
    """
    Generate a random dictionary based on a parameterized dict type.

    Args:
        dict_type: Optional dictionary type definition.
        min_length: Minimum number of items.
        max_length: Maximum number of items.

    Returns:
        Dictionary with randomly generated keys and values.
    """

    # 1. Doplnění defaultu
    _dict_type = dict[str, str] if dict_type is dict else dict_type

    # 2. Validations
    if not (
        get_origin(_dict_type) is dict
        and len(get_args(_dict_type)) == 2
        and type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_dict_type_origin(_dict_type)
        validate_dict_type_agrs_len(_dict_type)
        func_name = "randomize_dict"
        validate_min_length_is_int(min_length, func_name)
        validate_max_length_is_int(max_length, func_name)
        validate_min_length_is_non_negative(min_length, func_name)
        validate_max_length_is_non_negative(max_length, func_name)
        validate_min_length_le_max_length(min_length, max_length, func_name)

    # 3. Type processing
    key_type, value_type = get_args(_dict_type)

    # 4. Randomizers
    key_randomize = get_randomizer(key_type)
    value_randomize = get_randomizer(value_type)

    # 5. Length
    length = random.randint(min_length, max_length)

    # 6. Calculation
    return {
        key_randomize(): value_randomize()
        for _ in range(length)
    }
