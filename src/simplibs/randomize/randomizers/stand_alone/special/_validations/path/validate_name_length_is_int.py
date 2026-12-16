from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_name_length_is_int(
    name_length: Any
) -> None:
    """Validates that name_length is an integer."""

    if type(name_length) is int:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="name_length",
        value=name_length,
        problem=f"Expected an int, but received {type(name_length).__name__}.",
        expected="A positive integer representing filename length.",
        how_to_fix=(
            "Ensure you pass an integer value for name_length.",
            "Example: randomize_path(name_length=10)",
        ),
        context="Validation of 'name_length' parameter type in randomize_path().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_name_length_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `name_length` is strictly a Python `int` type in `randomize_path()`.
- Role in Architecture: Guards path generation configurations against non-integer filename length bounds.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(name_length) is int` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""