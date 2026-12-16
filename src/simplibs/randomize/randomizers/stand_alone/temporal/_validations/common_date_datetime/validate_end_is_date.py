from datetime import date, datetime
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_end_is_date(
    end: Any,
    type_name: str
) -> None:
    """Validates that end parameter is a date instance."""

    expected_type = datetime if type_name == "datetime" else date

    if type(end) is expected_type:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="end",
        value=end,
        problem=f"Expected a {type_name} instance, but received {type(end).__name__}.",
        expected=f"A datetime.{type_name} instance.",
        how_to_fix=(
            f"Ensure you pass a {type_name} object for end.",
            f"Example: randomize_{type_name}(end={type_name}(2025, 12, 31))",
        ),
        context=f"Validation of 'end' parameter type in randomize_{type_name}().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_end_is_date Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility (Shared / Common).
- Purpose: Enforces that `end` is strictly a Python `datetime.date` or `datetime.datetime` type (evaluated via `type_name`) across temporal randomizers (`randomize_date`, `randomize_datetime`).
- Role in Architecture: Guards temporal range configurations against non-temporal upper bounds using context-aware dynamic code examples.

## Consuming Elements / Target Functions
- `randomize_date`
- `randomize_datetime`

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(end) is date` to evaluate compliance. Returns silently if correct.
2. **Context Resolution:** Dynamically formats error messages and examples based on `type_name` (`date` or `datetime`).
3. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""