import math
import sys
from decimal import Decimal
from typing import Any


def _is_finite_bound(
    value: Any,
    type_name: str,
) -> bool:
    """Tells whether a numeric bound is usable: finite, and for float also representable as a float."""

    if isinstance(value, Decimal):
        return value.is_finite()

    if type_name == "float":
        return abs(value) <= sys.float_info.max

    if type(value) is float:
        return math.isfinite(value)

    return True


_DESIGN_NOTES = """
# _is_finite_bound Helper

## Conceptual Overview
- Type: Private Predicate.
- Purpose: Decides whether a bound of `randomize_float` or `randomize_decimal` is finite.
- Role in Architecture: Shared by `validate_min_value_is_finite` and `validate_max_value_is_finite`.

## Design & Implementation Details
- `randomize_float`: A bound must be a number that a float can hold. `abs(value) <= sys.float_info.max` is `False`
  for `nan`, `inf` and for an `int` too big for a float, and it raises no exception for any of them
  (`math.isfinite(10 ** 400)` would raise `OverflowError`).
- `randomize_decimal`: Any `int` is finite, however big. A `float` must be finite. A `Decimal` must not be `NaN` or `Infinity`.
"""
