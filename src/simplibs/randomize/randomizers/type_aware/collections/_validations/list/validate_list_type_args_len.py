from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_list_type_args_len(
    list_type: Any
) -> None:
    """Validates that list_type has exactly one type argument."""

    if len(get_args(list_type)) == 1:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ARGS_ERROR",
        label="list_type",
        value=list_type,
        problem="The list_type does not define exactly one type argument.",
        expected="A list type with one argument (item_type).",
        how_to_fix=(
            "Provide a list type with exactly one argument.",
            "Example: list[str]",
        ),
        context="Validation of list_type argument length in randomize_list().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_list_type_args_len Exception Helper

## Conceptual Overview
- Type: Conditional Argument Count Validation Utility.
- Purpose: Enforces that a parameterized list type hint contains exactly one type argument (`item_type`) in `randomize_list()`.
- Role in Architecture: Guards list generation configurations against malformed or unparameterized list type annotations.

## Execution Flow & Architecture

1. **Argument Count Check:** Uses `len(get_args(list_type)) == 1` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the count does not equal 1, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""