from typing import Any
# Outers
from ......exceptions import RandomizeError
# Inners
from ._is_finite_bound import _is_finite_bound


def validate_max_value_is_finite(
    max_value: Any,
    type_name: str,
) -> None:
    """Validates that max_value is a finite number."""

    if _is_finite_bound(max_value, type_name):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_NOT_FINITE_ERROR",
        label="max_value",
        value=max_value,
        problem=f"The max_value {max_value!r} is not a finite number that randomize_{type_name}() can work with.",
        expected="A finite number (no nan, no infinity" + (", and not bigger than a float can hold)." if type_name == "float" else ")."),
        how_to_fix=(
            "Pass a finite value for max_value.",
            f"Example: randomize_{type_name}(max_value=1000)",
        ),
        context=f"Validation of 'max_value' parameter in randomize_{type_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_value_is_finite Exception Helper

## Conceptual Overview
- Type: Conditional Value Validation Utility.
- Purpose: Enforces that `max_value` is finite in `randomize_float` and `randomize_decimal`.
- Role in Architecture: Mirror of `validate_min_value_is_finite` (see there for the reasons).

## Execution Flow & Architecture

1. **Finite Check:** Delegates to `_is_finite_bound`. Returns silently if valid.
2. **Structured Raising:** Raises a `RandomizeError` wrapping a `ValueError`.
"""
