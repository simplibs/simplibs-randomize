import random
import sys
from decimal import Decimal
# Inners
from ._tools import get_grid_bounds, to_decimal
from ._validations.decimal import (
    validate_exponent_is_int,
    validate_exponent_is_non_positive,
)
from ._validations.common_decimal_float_int import (
    raise_no_value_in_range,
    validate_min_value_is_numeric,
    validate_max_value_is_numeric,
    validate_min_value_is_finite,
    validate_max_value_is_finite,
    validate_min_value_le_max_value,
)


def randomize_decimal(
    *,
    min_value: float | Decimal = 0.0,
    max_value: float | Decimal = 1000.0,
    exponent: int = -2,
) -> Decimal:
    """
    Generates a random Decimal value.

    Args:
        min_value: Lower bound of the generated value (inclusive). Must be finite.
            A float is read the way it is written: 0.1 means Decimal('0.1').
            Defaults to 0.0.
        max_value: Upper bound of the generated value (inclusive). Must be finite.
            Defaults to 1000.0.
        exponent: Decimal precision exponent (e.g., -2 for hundredths).
            Must be non-positive.
            Defaults to -2.

    Returns:
        Random Decimal value with the given exponent, always inside [min_value, max_value].
        Every such value in the range is equally likely.

    Raises:
        RandomizeError: With error_name RANDOMIZE_PARAM_NO_VALUE_ERROR, when the range contains no value of the given exponent
            (e.g. 0.001 to 0.004 with exponent=-2).
    """

    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(exponent) is int
        and abs(min_value) <= sys.float_info.max
        and abs(max_value) <= sys.float_info.max
        and min_value <= max_value
        and exponent <= 0
    ):
        validate_min_value_is_numeric(min_value, "decimal")
        validate_max_value_is_numeric(max_value, "decimal")
        validate_min_value_is_finite(min_value, "decimal")
        validate_max_value_is_finite(max_value, "decimal")
        validate_min_value_le_max_value(min_value, max_value, "decimal")
        validate_exponent_is_int(exponent)
        validate_exponent_is_non_positive(exponent)

    # 2. Grid of values with the given exponent inside the range
    lower = to_decimal(min_value)
    upper = to_decimal(max_value)
    scale = 10 ** (-exponent)

    first, last = get_grid_bounds(lower.as_integer_ratio(), upper.as_integer_ratio(), scale)

    # 3. Empty grid
    if first > last:
        raise_no_value_in_range("decimal", min_value, max_value, "exponent", exponent)

    # 4. Calculation
    return Decimal(f"{random.randint(first, last)}E{exponent}")


_DESIGN_NOTES = """
# randomize_decimal

## Conceptual Overview
- Type: `Decimal` (Fixed-point / Arbitrary-precision number).
- Purpose: Represents exact decimal numbers without floating-point
  binary rounding errors (e.g., `0.1 + 0.2 == 0.3`).
- Use Case: Essential for financial calculations, monetary values,
  currency exchanges, invoice generation, and precise metrics.

## Purpose & Architecture
`randomize_decimal` is a stand-alone randomizer designed to generate
fixed-precision decimal numbers bounded within a given range.

## Design & Implementation Details
- Fast-path Validation: Inline checking verifies numeric types (`float` and `int`; a `Decimal` bound goes through the
  validators, which accept it), finite bounds, correct order (`min <= max`), and a non-positive integer exponent.
  Detailed validation functions fire only on invalid inputs.
- Bounds As Written: `to_decimal` converts a float through `repr`, so `0.1` means `Decimal('0.1')` and not the binary
  value 0.1000000000000000055... Integers and `Decimal` bounds are used as they are.
- Grid Selection: The result is drawn uniformly from the values `k * 10 ** exponent` that lie inside the range.
  `get_grid_bounds` finds the first and the last `k` with exact integer arithmetic, and the result is built as
  `Decimal(f"{k}E{exponent}")`. That is exact, always inside the range, keeps the exponent (`Decimal('1.00')`),
  and does not depend on the precision of the decimal context. The earlier `quantize()` raised `decimal.InvalidOperation`
  for results with more than 28 digits (`max_value=1e30`) and could round a value out of the range.
- Empty Grid: When no grid point lies in the range, `raise_no_value_in_range` raises `RANDOMIZE_PARAM_NO_VALUE_ERROR`.
- Exponent Constraints: Requires `exponent <= 0` (e.g., `-2` maps to `0.01` precision).

## Default Values & Edge Cases
- Default: `min_value = 0.0`, `max_value = 1000.0`, `exponent = -2`.
- Equal Bounds (`min_value == max_value`): Returns that value if it has the given exponent or fewer decimal places,
  otherwise raises `RANDOMIZE_PARAM_NO_VALUE_ERROR`.
- Zero Exponent (`exponent = 0`): Returns whole numbers.
- Non-finite Bounds: `nan`, infinity and `Decimal('NaN')` / `Decimal('Infinity')` are rejected (`RANDOMIZE_PARAM_NOT_FINITE_ERROR`).
"""
