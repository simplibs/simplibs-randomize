def get_grid_bounds(
    lower_ratio: tuple[int, int],
    upper_ratio: tuple[int, int],
    scale: int,
) -> tuple[int, int]:
    """Returns the first and the last whole number k, for which lower <= k / scale <= upper."""

    lower_numerator, lower_denominator = lower_ratio
    upper_numerator, upper_denominator = upper_ratio

    first = -((-lower_numerator * scale) // lower_denominator)
    last = (upper_numerator * scale) // upper_denominator

    return first, last


_DESIGN_NOTES = """
# get_grid_bounds Helper

## Conceptual Overview
- Type: Exact Integer Arithmetic Utility.
- Purpose: Finds which points of a decimal grid lie inside an interval. With `scale = 10 ** digits`, the grid
  is `k / scale` for whole numbers `k` (for `digits = 2`: ..., 0.00, 0.01, 0.02, ...).
- Role in Architecture: Shared by `randomize_float` and `randomize_decimal`, which pick `k` uniformly from `[first, last]`.

## Design & Implementation Details
- Ratios: The bounds are passed as `(numerator, denominator)` pairs (`float.as_integer_ratio()`,
  `Decimal.as_integer_ratio()`), so the result is exact for any magnitude. No float rounding, no overflow.
- Ceiling & Floor: `first` is the ceiling of `lower * scale` and `last` is the floor of `upper * scale`,
  both computed with integer division only.
- Empty Grid: When the interval contains no grid point, `first > last`. The caller decides what to do (both raise
  `RANDOMIZE_PARAM_NO_VALUE_ERROR`).
"""
