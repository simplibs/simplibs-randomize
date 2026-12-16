from typing import Any
# Outers
from ......exceptions import RandomizeError
# Inners
from ._is_finite_bound import _is_finite_bound


def validate_min_value_is_finite(
    min_value: Any,
    type_name: str,
) -> None:
    """Validates that min_value is a finite number."""

    if _is_finite_bound(min_value, type_name):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_NOT_FINITE_ERROR",
        label="min_value",
        value=min_value,
        problem=f"The min_value {min_value!r} is not a finite number that randomize_{type_name}() can work with.",
        expected="A finite number (no nan, no infinity" + (", and not bigger than a float can hold)." if type_name == "float" else ")."),
        how_to_fix=(
            "Pass a finite value for min_value.",
            f"Example: randomize_{type_name}(min_value=0)",
        ),
        context=f"Validation of 'min_value' parameter in randomize_{type_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_value_is_finite Exception Helper

## Conceptual Overview
- Type: Conditional Value Validation Utility.
- Purpose: Enforces that `min_value` is finite in `randomize_float` and `randomize_decimal`.
- Role in Architecture: `nan` and infinity would break the range arithmetic (and `nan` made `min_value <= max_value`
  report a misleading "min is greater than max"), so they are rejected explicitly, before the order of the bounds is checked.

## Execution Flow & Architecture

1. **Finite Check:** Delegates to `_is_finite_bound`. Returns silently if valid.
2. **Structured Raising:** Raises a `RandomizeError` wrapping a `ValueError`.
"""
