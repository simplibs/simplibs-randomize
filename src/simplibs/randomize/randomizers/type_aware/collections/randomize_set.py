import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.value_type_name import value_type_name
# Inners
from ._validations.set import (
    validate_set_type_origin,
    validate_set_type_args_len,
    validate_max_attempts_is_int,
    validate_max_attempts_is_non_negative,
)
from ._validations.common import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


@value_type_name("set_type")
def randomize_set(
    set_type: Any = set[str],
    *,
    min_length: int = 1,
    max_length: int = 5,
    max_attempts: int = 50,
) -> set[Any]:
    """
    Generate a random set based on a parameterized set type.

    Args:
        set_type: Optional set type definition.
        min_length: Minimum number of unique items.
        max_length: Maximum number of unique items.
        max_attempts: Maximum attempts to fill the set due to duplicate values.

    Returns:
        Set with randomly generated unique items.
    """

    # 1. Doplnění defaultu
    _set_type = set[str] if set_type is set else set_type

    # 2. Validations
    if not (
        get_origin(_set_type) is set
        and len(get_args(_set_type)) == 1
        and type(min_length) is int
        and type(max_length) is int
        and type(max_attempts) is int
        and min_length >= 0
        and max_length >= 0
        and max_attempts >= 0
        and min_length <= max_length
    ):
        validate_set_type_origin(_set_type)
        validate_set_type_args_len(_set_type)
        func_name = "randomize_tuple"
        validate_min_length_is_int(min_length, func_name)
        validate_max_length_is_int(max_length, func_name)
        validate_max_attempts_is_int(max_attempts)
        validate_min_length_is_non_negative(min_length, func_name)
        validate_max_length_is_non_negative(max_length, func_name)
        validate_max_attempts_is_non_negative(max_attempts)
        validate_min_length_le_max_length(min_length, max_length, func_name)

    # 3. Type processing
    (item_type,) = get_args(_set_type)

    # 4. Randomizer
    item_randomize = get_randomizer(item_type)

    # 5. Length
    target_length = random.randint(min_length, max_length)

    # 6. Calculation
    result: set[Any] = set()
    attempts = 0

    while len(result) < target_length and attempts < max_attempts:
        result.add(item_randomize())
        attempts += 1

    return result
