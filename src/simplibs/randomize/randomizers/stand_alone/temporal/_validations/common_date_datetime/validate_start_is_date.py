from datetime import date, datetime
from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_start_is_date(
    start: Any,
    type_name: str
) -> None:
    """Validates that start parameter is a date instance."""

    expected_type = datetime if type_name == "datetime" else date

    if type(start) is expected_type:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="start",
        value=start,
        problem=f"Expected a {type_name} instance, but received {type(start).__name__}.",
        expected=f"A datetime.{type_name} instance.",
        how_to_fix=(
            f"Ensure you pass a {type_name} object for start.",
            f"Example: randomize_{type_name}(start={type_name}(2020, 1, 1))",
        ),
        context=f"Validation of 'start' parameter type in randomize_{type_name}().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_start_is_date Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility (Shared / Common).
- Purpose: Enforces that `start` is strictly a Python `datetime.date` or `datetime.datetime` type (evaluated via `type_name`) across temporal randomizers (`randomize_date`, `randomize_datetime`).
- Role in Architecture: Guards temporal range configurations against non-temporal lower bounds using context-aware dynamic code examples.

## Consuming Elements / Target Functions
- `randomize_date`
- `randomize_datetime`

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(start) is date` to evaluate compliance. Returns silently if correct.
2. **Context Resolution:** Dynamically formats error messages and examples based on `type_name` (`date` or `datetime`).
3. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""