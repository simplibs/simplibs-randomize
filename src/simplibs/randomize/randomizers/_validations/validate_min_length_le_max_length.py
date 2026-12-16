# Outers
from ...exceptions import RandomizeError
# Inners
from ._get_value_type_example import _get_value_type_example


def validate_min_length_le_max_length(
    min_length: int,
    max_length: int,
    type_name: str,
) -> None:
    """Validates that min_length is less than or equal to max_length."""

    if min_length <= max_length:
        return

    func_name = f"randomize_{type_name}"
    value_type_example = _get_value_type_example(type_name)
    param_example = "min_length=1, max_length=5"

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_RANGE_ERROR",
        label="min_length vs max_length",
        value=(min_length, max_length),
        problem=f"min_length ({min_length}) is greater than max_length ({max_length}).",
        expected="min_length must be less than or equal to max_length.",
        how_to_fix=(
            "Ensure min_length <= max_length.",
            f"Example: {func_name}({value_type_example}{param_example})",
        ),
        context=f"Validation of length range in {func_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_length_le_max_length Exception Helper

## Conceptual Overview
- Type: Conditional Range Comparison Validation Utility (Shared / Common).
- Purpose: Enforces that `min_length <= max_length` across both collection randomizers (`randomize_dict`, `randomize_list`, `randomize_set`, `randomize_tuple`) and primitive randomizers (`randomize_str`, `randomize_bytes`).
- Role in Architecture: Guards against inverted length boundaries using context-aware dynamic code examples generated via `_get_value_type_example()`.

## Consuming Elements / Target Functions
- `randomize_dict`
- `randomize_list`
- `randomize_set`
- `randomize_tuple`
- `randomize_str`
- `randomize_bytes`

## Execution Flow & Architecture

1. **Comparison Check:** Verifies if `min_length <= max_length`. Returns silently if valid.
2. **Context Resolution:** Dynamically constructs the target function name (`randomize_{type_name}`) and retrieves type hints via `_get_value_type_example(type_name)`.
3. **Structured Raising:** If `min_length > max_length`, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps, code examples, and range boundary context.
"""