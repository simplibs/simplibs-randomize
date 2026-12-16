from typing import Any
# Outers
from ...exceptions import RandomizeError
# Inners
from ._get_value_type_example import _get_value_type_example


def validate_max_length_is_int(
    max_length: Any,
    type_name: str,
) -> None:
    """Validates that max_length is an integer."""

    if type(max_length) is int:
        return

    func_name = f"randomize_{type_name}"
    value_type_example = _get_value_type_example(type_name)
    param_example = "max_length=5"

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="max_length",
        value=max_length,
        problem=f"Expected an int, but received {type(max_length).__name__}.",
        expected=f"A non-negative integer representing maximum {type_name} length.",
        how_to_fix=(
            "Ensure you pass an integer value for max_length.",
            f"Example: {func_name}({value_type_example}{param_example})",
        ),
        context=f"Validation of 'max_length' parameter type in {func_name}().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_length_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility (Shared / Common).
- Purpose: Enforces that `max_length` is strictly a Python `int` type across both collection randomizers (`randomize_dict`, `randomize_list`, `randomize_set`, `randomize_tuple`) and primitive randomizers (`randomize_str`, `randomize_bytes`).
- Role in Architecture: Guards length configurations against non-integer maximum length bounds using context-aware dynamic code examples generated via `_get_value_type_example()`.

## Consuming Elements / Target Functions
- `randomize_dict`
- `randomize_list`
- `randomize_set`
- `randomize_tuple`
- `randomize_str`
- `randomize_bytes`

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(max_length) is int` to evaluate compliance. Returns immediately if correct.
2. **Context Resolution:** Dynamically constructs the target function name (`randomize_{type_name}`) and retrieves any required type hints via `_get_value_type_example(type_name)`.
3. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise, context-aware usage instructions and examples.
"""