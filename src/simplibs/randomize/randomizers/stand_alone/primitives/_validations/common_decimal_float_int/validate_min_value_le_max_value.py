from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_min_value_le_max_value(
    min_value: Any,
    max_value: Any,
    type_name: str,
) -> None:
    """Validates that min_value is less than or equal to max_value."""

    if min_value <= max_value:
        return

    params = (
        "min_value=0, max_value=100"
        if type_name == "int"
        else "min_value=0.0, max_value=100.0"
    )

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_RANGE_ERROR",
        label="min_value vs max_value",
        value=(min_value, max_value),
        problem=f"min_value ({min_value}) is greater than max_value ({max_value}).",
        expected="min_value must be less than or equal to max_value.",
        how_to_fix=(
            "Ensure min_value <= max_value.",
            f"Example: randomize_{type_name}({params})",
        ),
        context=f"Validation of boundaries in randomize_{type_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_value_le_max_value Exception Helper

## Conceptual Overview
- Type: Conditional Interval Validation Utility (Shared / Common).
- Purpose: Enforces that `min_value` does not exceed `max_value` (`min_value <= max_value`) across numeric randomizers (`randomize_decimal`, `randomize_float`, `randomize_int`).
- Role in Architecture: Guards numeric range generation against inverted boundary intervals with context-aware dynamic code examples.

## Consuming Elements / Target Functions
- `randomize_decimal`
- `randomize_float`
- `randomize_int`

## Execution Flow & Architecture

1. **Interval Check:** Verifies if `min_value <= max_value`. Returns silently if valid.
2. **Context Resolution:** Determines appropriate parameter configuration examples based on the target type (`int` vs float-based types).
3. **Structured Raising:** If `min_value` is greater than `max_value`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps.
"""