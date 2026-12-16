from typing import Any, get_origin, Set
# Outers
from ......exceptions import RandomizeError


def validate_set_type_origin(
    set_type: Any
) -> None:
    """Validates that set_type has set as its origin."""

    if get_origin(set_type) is set or set_type in (set, Set):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
        label="set_type",
        value=set_type,
        problem="The set_type origin is not 'set'.",
        expected="A parameterized set type such as set[str].",
        how_to_fix=(
            "Ensure that you pass a parameterized set type.",
            "Example: randomize_set(set[str])",
        ),
        context="Validation of set_type origin in randomize_set().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_set_type_origin Exception Helper

## Conceptual Overview
- Type: Conditional Type Origin Validation Utility.
- Purpose: Enforces that `set_type` resolves to a Python `set` origin in `randomize_set()`.
- Role in Architecture: Guards set generation configurations against unsupported or non-set type hints.

## Execution Flow & Architecture

1. **Origin Check:** Uses `get_origin(set_type) is set` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the origin is not `set`, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""