from typing import Any, get_origin, List
# Outers
from ......exceptions import RandomizeError


def validate_list_type_origin(
    list_type: Any
) -> None:
    """Validates that list_type has list as its origin."""

    if get_origin(list_type) is list or list_type in (list, List):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
        label="list_type",
        value=list_type,
        problem="The list_type origin is not 'list'.",
        expected="A parameterized list type such as list[str].",
        how_to_fix=(
            "Ensure that you pass a parameterized list type.",
            "Example: randomize_list(list[str])",
        ),
        context="Validation of list_type origin in randomize_list().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_list_type_origin Exception Helper

## Conceptual Overview
- Type: Conditional Type Origin Validation Utility.
- Purpose: Enforces that `list_type` resolves to a Python `list` origin in `randomize_list()`.
- Role in Architecture: Guards list generation configurations against unsupported or non-list type hints.

## Execution Flow & Architecture

1. **Origin Check:** Uses `get_origin(list_type) is list` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the origin is not `list`, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""