import random
import sys
# Inners
from ._tools import get_grid_bounds
from ._validations.float import (
    validate_ndigits_is_int,
    validate_ndigits_is_non_negative,
)
from ._validations.common_decimal_float_int import (
    raise_no_value_in_range,
    validate_min_value_is_numeric,
    validate_max_value_is_numeric,
    validate_min_value_is_finite,
    validate_max_value_is_finite,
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

    Args:
        min_value: Lower bound of the generated value (inclusive). Must be finite.
            Defaults to 0.0.
        max_value: Upper bound of the generated value (inclusive). Must be finite.
            Defaults to 1000.0.
        ndigits: Number of decimal places of the generated value.
            Defaults to 2.

    Returns:
        Random float with at most ndigits decimal places, always inside [min_value, max_value].
        Every such value in the range is equally likely.

    Raises:
        RandomizeError: With error_name RANDOMIZE_PARAM_NO_VALUE_ERROR, when the range contains no value with ndigits decimal places
            (e.g. 0.001 to 0.004 with ndigits=2).
    """

    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(ndigits) is int
        and abs(min_value) <= sys.float_info.max
        and abs(max_value) <= sys.float_info.max
        and min_value <= max_value
        and ndigits >= 0
    ):
        validate_min_value_is_numeric(min_value, "float")
        validate_max_value_is_numeric(max_value, "float")
        validate_min_value_is_finite(min_value, "float")
        validate_max_value_is_finite(max_value, "float")
        validate_min_value_le_max_value(min_value, max_value, "float")
        validate_ndigits_is_int(ndigits)
        validate_ndigits_is_non_negative(ndigits)

    # 2. Grid of values with ndigits decimal places inside the range
    lower = float(min_value)
    upper = float(max_value)
    scale = 10 ** ndigits

    first, last = get_grid_bounds(lower.as_integer_ratio(), upper.as_integer_ratio(), scale)

    # 3. Grid points that are the bound itself as a float (0.1 is a legal bound,
    #    although the float 0.1 is a little bigger than the decimal 0.1)
    if (first - 1) / scale >= lower:
        first -= 1
    if (last + 1) / scale <= upper:
        last += 1

    # 4. Empty grid
    if first > last:
        raise_no_value_in_range("float", min_value, max_value, "ndigits", ndigits)

    # 5. Calculation
    return random.randint(first, last) / scale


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
bounded floating-point numbers with a given number of decimal places.

## Design & Implementation Details
- Fast-path Validation: Validates numeric types for bounds, integer type
  for precision, finite bounds (`abs(value) <= sys.float_info.max`, which is `False` for `nan` and infinity),
  proper order (`min <= max`), and non-negative `ndigits`.
  Delegates to specialized functions on failure.
- Grid Selection: The result is drawn uniformly from the values `k / 10 ** ndigits` that lie inside
  `[min_value, max_value]`. `get_grid_bounds` finds the first and the last `k` with exact integer arithmetic
  (`float.as_integer_ratio()`), so there is no overflow for huge ranges (`-1e308` to `1e308` used to give `inf`)
  and the result can never leave the range.
  Rounding a value drawn from `random.uniform()` could: `round(0.0031, 2)` is `0.0`, outside `0.001` to `0.004`.
  It also gave the two bounds half the probability of every other value; on the grid all values are equally likely.
- Bounds As Written: The decimal `0.1` is not exactly representable, the float `0.1` is slightly bigger.
  Computed exactly, `min_value=0.1` would silently exclude the grid point `0.1`. Step 3 therefore also accepts the neighbouring
  grid point whose float value is not beyond the bound, so `0.1` to `0.5` with `ndigits=1` includes `0.1`.
- Empty Grid: When no grid point lies in the range, `raise_no_value_in_range` raises `RANDOMIZE_PARAM_NO_VALUE_ERROR`.

## Default Values & Edge Cases
- Default: `min_value = 0.0`, `max_value = 1000.0`, `ndigits = 2`.
- Equal Bounds (`min_value == max_value`): Returns that value if it has at most `ndigits` decimal places, otherwise raises
  `RANDOMIZE_PARAM_NO_VALUE_ERROR`.
- Zero Decimal Places (`ndigits = 0`): Returns a whole number as a float (e.g., `42.0`).
- Non-finite Bounds: `nan`, infinity and integers too big for a float are rejected (`RANDOMIZE_PARAM_NOT_FINITE_ERROR`).
"""
