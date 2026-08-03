import random
from decimal import Decimal
# Inners
from ._validations.decimal import (
    validate_min_value_is_numeric,
    validate_max_value_is_numeric,
    validate_min_value_le_max_value,
    validate_exponent_is_int,
    validate_exponent_is_non_positive,
)


def randomize_decimal(
    *,
    min_value: float = 0.0,
    max_value: float = 1000.0,
    exponent: int = -2,
) -> Decimal:
    """
    Vygeneruje náhodnou Decimal hodnotu.

    Parametry:
        min_value: dolní hranice.
        max_value: horní hranice.
        exponent: počet desetinných míst (např. -2 = na setiny).

    Návratová hodnota:
        Náhodná Decimal zaokrouhlená na daný exponent.
    """

    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(exponent) is int
        and min_value <= max_value
        and exponent <= 0
    ):
        validate_min_value_is_numeric(min_value)
        validate_max_value_is_numeric(max_value)
        validate_min_value_le_max_value(min_value, max_value)
        validate_exponent_is_int(exponent)
        validate_exponent_is_non_positive(exponent)

    # 2. Calculation
    value = random.uniform(float(min_value), float(max_value))
    target_precision = Decimal(f"1e{exponent}")
    return Decimal(str(value)).quantize(target_precision)