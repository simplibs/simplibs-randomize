from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_union_type_has_args(
    union_type: Any
) -> None:
    """Validates that union_type defines at least one type argument."""

    if len(get_args(union_type)) >= 1:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_UNION_EMPTY_ERROR",
        label="union_type",
        value=union_type,
        problem="The union_type does not define any type arguments.",
        expected="A Union with at least one type.",
        how_to_fix=(
            "Pass a parameterized Union, not the bare Union, which has no variants.",
            "Provide a Union type with one or more types.",
            "Example: int | str",
        ),
        context="Validation of union_type argument count in randomize_union().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_union_type_has_args Exception Helper

## Conceptual Overview
- Type: Conditional Argument Count Validation Utility.
- Purpose: Enforces that a parameterized `Union` type hint contains at least one type argument in `randomize_union()`.
- Role in Architecture: Guards union generation configurations against empty or unparameterized union annotations.

## Execution Flow & Architecture

1. **Argument Count Check:** Uses `len(get_args(union_type)) >= 1` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If no arguments are provided, raises a `RandomizeError` wrapping a `ValueError` with precise usage examples.
"""