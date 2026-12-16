from typing import Any, get_args
# Outers
from ......exceptions import RandomizeError


def validate_literal_type_has_values(
    literal_type: Any
) -> None:
    """Validates that literal_type defines at least one value."""

    if len(get_args(literal_type)) >= 1:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_LITERAL_EMPTY_ERROR",
        label="literal_type",
        value=literal_type,
        problem="The literal_type does not define any values.",
        expected="A Literal with at least one value.",
        how_to_fix=(
            "Pass a parameterized Literal, not the bare Literal, which lists no values.",
            "Provide a Literal type with one or more values.",
            "Example: Literal[1]",
            "Example: Literal['A', 'B']",
        ),
        context="Validation of literal_type value count in randomize_literal().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_literal_type_has_values Exception Helper

## Conceptual Overview
- Type: Conditional Value Count Validation Utility.
- Purpose: Enforces that a parameterized `Literal` type hint contains at least one value argument in `randomize_literal()`.
- Role in Architecture: Guards literal generation configurations against empty or unparameterized literal annotations.

## Execution Flow & Architecture

1. **Value Count Check:** Uses `len(get_args(literal_type)) >= 1` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If no values are provided, raises a `RandomizeError` wrapping a `ValueError` with precise usage examples.
"""