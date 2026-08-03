import random
# Inners
from ._validations.float import (
    validate_min_value_is_numeric,
    validate_max_value_is_numeric,
    validate_min_value_le_max_value,
    validate_ndigits_is_int,
    validate_ndigits_is_non_negative,
)


def randomize_float(
    *,
    min_value: float = 0.0,
    max_value: float = 1000.0,
    ndigits: int = 2,
) -> float:
    """
    Vygeneruje náhodné desetinné číslo v daném rozsahu.

    Parametry:
        min_value: dolní hranice.
        max_value: horní hranice.
        ndigits: počet desetinných míst pro zaokrouhlení.

    Návratová hodnota:
        Náhodný float zaokrouhlený na ndigits míst.
    """

    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(ndigits) is int
        and min_value <= max_value
        and ndigits >= 0
    ):
        validate_min_value_is_numeric(min_value)
        validate_max_value_is_numeric(max_value)
        validate_min_value_le_max_value(min_value, max_value)
        validate_ndigits_is_int(ndigits)
        validate_ndigits_is_non_negative(ndigits)

    # 2. Calculation
    return round(random.uniform(float(min_value), float(max_value)), ndigits)