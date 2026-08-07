import random
# Inners
from ._validations.float import (
    validate_ndigits_is_int,
    validate_ndigits_is_non_negative,
)
from ._validations.common_decimal_foat_int import (
    validate_min_value_is_numeric,
    validate_max_value_is_numeric,
    validate_min_value_le_max_value,
)


def randomize_float(
    *,
    min_value: float = 0.0,
    max_value: float = 1000.0,
    ndigits: int = 2,
) -> float:
    """
    Generates a random floating-point number within a specified range.

    Parameters:
        min_value (float, optional):
            Lower bound of the generated value.
            Defaults to 0.0.
        max_value (float, optional):
            Upper bound of the generated value.
            Defaults to 1000.0.
        ndigits (int, optional):
            Number of decimal places to round to.
            Defaults to 2.

    Returns:
        float:
            Random float rounded to ndigits decimal places.
    """

    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(ndigits) is int
        and min_value <= max_value
        and ndigits >= 0
    ):
        validate_min_value_is_numeric(min_value, "float")
        validate_max_value_is_numeric(max_value, "float")
        validate_min_value_le_max_value(min_value, max_value, "float")
        validate_ndigits_is_int(ndigits)
        validate_ndigits_is_non_negative(ndigits)

    # 2. Calculation
    return round(random.uniform(float(min_value), float(max_value)), ndigits)


_DESIGN_NOTES = """
# randomize_float

## Conceptual Overview
- Type: `float` (Double-precision floating-point number).
- Purpose: Represents continuous numerical values with fractional parts 
  using IEEE 754 standard double-precision.
- Use Case: Used for scientific measurements, physical properties, 
  percentage calculations, probabilities, and general numeric modeling.

## Purpose & Architecture
`randomize_float` is a stand-alone randomizer designed to generate 
bounded continuous floating-point numbers rounded to a specific digit count.

## Design & Implementation Details
- Fast-path Validation: Validates numeric types for bounds, integer type 
  for precision, proper order (`min <= max`), and non-negative `ndigits`. 
  Delegates to specialized functions on failure.
- Generation & Rounding: Employs `random.uniform()` to obtain a float 
  in the continuous interval `[min_value, max_value]` and rounds 
  the result via standard `round(val, ndigits)`.

## Default Values & Edge Cases
- Default: `min_value = 0.0`, `max_value = 1000.0`, `ndigits = 2`.
- Equal Bounds (`min_value == max_value`): Always returns `float(min_value)` 
  rounded to `ndigits`.
- Zero Decimal Places (`ndigits = 0`): Returns a float value rounded 
  to the nearest whole number (e.g., `42.0`).
"""