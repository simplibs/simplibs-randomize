from typing import Any, NoReturn
# Outers
from ......exceptions import RandomizeError


def raise_no_value_in_range(
    type_name: str,
    min_value: Any,
    max_value: Any,
    precision_name: str,
    precision_value: int,
) -> NoReturn:
    """Raises an exception indicating that no value of the requested precision lies between min_value and max_value."""

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_NO_VALUE_ERROR",
        label=f"{precision_name} / range",
        value=(min_value, max_value),
        problem=(
            f"No value with {precision_name}={precision_value} lies between min_value ({min_value!r}) and max_value ({max_value!r}).",
            "The range is narrower than the step of the requested precision and contains none of its values.",
        ),
        expected=f"A range that contains at least one value of the precision given by {precision_name}.",
        how_to_fix=(
            "Widen the range between min_value and max_value.",
            f"Or request a finer precision: increase {precision_name} (for float and decimal alike, a smaller step).",
            f"Example: randomize_{type_name}(min_value={min_value!r}, max_value={max_value!r}, {precision_name}=...)",
        ),
        context=f"Selection of a value on the precision grid in randomize_{type_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_no_value_in_range Exception Helper

## Conceptual Overview
- Type: Structured Exception Raising Utility.
- Purpose: Signals that the interval `[min_value, max_value]` contains no point of the grid defined by `ndigits`
  (`randomize_float`) or `exponent` (`randomize_decimal`).
- Role in Architecture: Replaces the earlier behaviour of rounding a value that was drawn inside the range to a number
  outside of it (e.g. `0.0` for the range `0.001` to `0.004` with `ndigits=2`).

## Design & Implementation Details
- Return type is `NoReturn`, so type checkers know that the code after the call is unreachable.
- The precision parameter is passed by name and value (`ndigits` or `exponent`), so the message names the right one.
  For `exponent` a finer precision means a more negative value, for `ndigits` a bigger one; the hint says it as "finer".
"""
