from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_dict_type_args_len(
    dict_type: Any
) -> None:
    """Validates that dict_type has exactly two type arguments."""

    if len(get_args(dict_type)) == 2:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ARGS_ERROR",
        label="dict_type",
        value=dict_type,
        problem="The dict_type does not define exactly two type arguments.",
        expected="A dict type with two arguments (key_type, value_type).",
        how_to_fix=(
            "Provide a dict type with exactly two arguments.",
            "Example: dict[str, int]",
        ),
        context="Validation of dict_type argument length in randomize_dict().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_dict_type_args_len Exception Helper

## Conceptual Overview
- Type: Conditional Argument Count Validation Utility.
- Purpose: Enforces that a parameterized dictionary type hint contains exactly two type arguments (`key_type` and `value_type`) in `randomize_dict()`.
- Role in Architecture: Guards dictionary generation configurations against malformed or partially specified dictionary type annotations.

## Execution Flow & Architecture

1. **Argument Count Check:** Uses `len(get_args(dict_type)) == 2` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the count does not equal 2, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""