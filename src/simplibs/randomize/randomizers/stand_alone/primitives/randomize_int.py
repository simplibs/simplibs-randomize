import random
# Inners
from ._validations.int import (
    validate_min_value_is_int,
    validate_max_value_is_int,
    validate_min_value_le_max_value,
)


def randomize_int(
    *,
    min_value: int = 0,
    max_value: int = 1000
) -> int:
    """
    Vygeneruje náhodné celé číslo v daném rozsahu.

    Parametry:
        min_value: dolní hranice (včetně).
        max_value: horní hranice (včetně).

    Návratová hodnota:
        Náhodný int z intervalu [min_value, max_value].
    """

    # 1. Validations
    if not (
        type(min_value) is int
        and type(max_value) is int
        and min_value <= max_value
    ):
        validate_min_value_is_int(min_value)
        validate_max_value_is_int(max_value)
        validate_min_value_le_max_value(min_value, max_value)

    # 2. Calculation
    return random.randint(min_value, max_value)