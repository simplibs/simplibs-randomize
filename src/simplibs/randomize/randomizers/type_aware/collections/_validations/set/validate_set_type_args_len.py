from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_set_type_args_len(
    set_type: Any
) -> None:
    """Validates that set_type has exactly one type argument."""

    if len(get_args(set_type)) == 1:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ARGS_ERROR",
        label="set_type",
        value=set_type,
        problem="The set_type does not define exactly one type argument.",
        expected="A set type with one argument (item_type).",
        how_to_fix=(
            "Provide a set type with exactly one argument.",
            "Example: set[str]",
        ),
        context="Validation of set_type argument length in randomize_set().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_set_type_args_len Exception Helper

## Conceptual Overview
- Type: Conditional Argument Count Validation Utility.
- Purpose: Enforces that a parameterized set type hint contains exactly one type argument (`item_type`) in `randomize_set()`.
- Role in Architecture: Guards set generation configurations against malformed or unparameterized set type annotations.

## Execution Flow & Architecture

1. **Argument Count Check:** Uses `len(get_args(set_type)) == 1` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the count does not equal 1, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""