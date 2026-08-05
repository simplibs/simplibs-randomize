from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_tuple_type_args_not_empty(
    tuple_type: Any
) -> None:
    """Validates that tuple_type defines at least one type argument."""

    if len(get_args(tuple_type)) >= 1:
        return

    raise RandomizeError(
        error_name="INVALID TYPE ARGUMENTS",
        label="tuple_type",
        value=tuple_type,
        problem="The tuple_type does not define any type arguments.",
        expected="A tuple type with at least one argument.",
        how_to_fix=(
            "Provide a tuple type with one or more arguments.",
            "Example: tuple[str]",
            "Example: tuple[int, float, str]",
        ),
        context="Validation of tuple_type argument count in randomize_tuple().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_tuple_type_args_not_empty Exception Helper

## Conceptual Overview
- Type: Conditional Argument Count Validation Utility.
- Purpose: Enforces that a parameterized tuple type hint contains at least one type argument in `randomize_tuple()`.
- Role in Architecture: Guards tuple generation configurations against empty or unparameterized tuple type annotations.

## Execution Flow & Architecture

1. **Argument Count Check:** Uses `len(get_args(tuple_type)) >= 1` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If no arguments are provided, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""