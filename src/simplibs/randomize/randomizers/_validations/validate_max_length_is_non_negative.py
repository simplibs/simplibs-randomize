# Outers
from ...exceptions import RandomizeError
# Inners
from ._get_value_type_example import _get_value_type_example


def validate_max_length_is_non_negative(
    max_length: int,
    type_name: str,
) -> None:
    """Validates that max_length is non-negative (>= 0)."""

    if max_length >= 0:
        return

    func_name = f"randomize_{type_name}"
    value_type_example = _get_value_type_example(type_name)
    param_example = "max_length=5"

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="max_length",
        value=max_length,
        problem=f"The {type_name} max_length value cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_length value that is 0 or greater.",
            f"Example: {func_name}({value_type_example}{param_example})",
        ),
        context=f"Validation of 'max_length' parameter bounds in {func_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_length_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility (Shared / Common).
- Purpose: Enforces that `max_length` is non-negative (`>= 0`) across both collection randomizers (`randomize_dict`, `randomize_list`, `randomize_set`, `randomize_tuple`) and primitive randomizers (`randomize_str`, `randomize_bytes`).
- Role in Architecture: Guards length configurations against negative maximum length bounds using context-aware dynamic code examples generated via `_get_value_type_example()`.

## Consuming Elements / Target Functions
- `randomize_dict`
- `randomize_list`
- `randomize_set`
- `randomize_tuple`
- `randomize_str`
- `randomize_bytes`

## Execution Flow & Architecture

1. **Range Check:** Verifies if `max_length >= 0`. Returns silently if valid.
2. **Context Resolution:** Dynamically constructs the target function name (`randomize_{type_name}`) and retrieves type hints via `_get_value_type_example(type_name)`.
3. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps, code examples, and bounds context.
"""