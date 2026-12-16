from decimal import Decimal
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_max_value_is_numeric(
    max_value: Any,
    type_name: str,
) -> None:
    """Validates that max_value is a float or int (and for randomize_decimal also a Decimal)."""

    if type(max_value) in (float, int):
        return

    if type_name == "decimal" and isinstance(max_value, Decimal):
        return

    expected_types = "float, int or Decimal" if type_name == "decimal" else "float or int"

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="max_value",
        value=max_value,
        problem=f"Expected {expected_types}, but received {type(max_value).__name__}.",
        expected=f"A numeric value ({expected_types}) for max_value.",
        how_to_fix=(
            "Ensure you pass a float or integer for max_value.",
            f"Example: randomize_{type_name}(max_value=1000.0)",
        ),
        context=f"Validation of 'max_value' parameter type in randomize_{type_name}().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_value_is_numeric Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility (Shared / Common).
- Purpose: Enforces that `max_value` is either a Python `float` or `int` type across numeric randomizers (`randomize_decimal`, `randomize_float`).
  `randomize_decimal` additionally accepts `decimal.Decimal` (selected by `type_name`).
- Role in Architecture: Guards numeric range configurations against non-numeric maximum boundaries using context-aware dynamic code examples.

## Consuming Elements / Target Functions
- `randomize_decimal`
- `randomize_float`

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(max_value) in (float, int)` (so `bool` is rejected) and, for `type_name == "decimal"`, `isinstance(..., Decimal)`. Returns silently if correct.
2. **Context Resolution:** Dynamically constructs the target function name (`randomize_{type_name}`) within error metadata.
3. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""