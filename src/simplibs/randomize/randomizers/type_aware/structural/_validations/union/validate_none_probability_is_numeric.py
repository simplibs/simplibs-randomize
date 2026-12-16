from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_none_probability_is_numeric(
    none_probability: Any
) -> None:
    """Validates that none_probability is a float or an int."""

    if type(none_probability) in (float, int):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="none_probability",
        value=none_probability,
        problem=f"Expected a float or an int, but received {type(none_probability).__name__}.",
        expected="A number between 0 and 1.",
        how_to_fix=(
            "Ensure you pass a number for none_probability.",
            "Example: randomize_union(int | None, none_probability=0.3)",
        ),
        context="Validation of none_probability type in randomize_union().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_none_probability_is_numeric Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `none_probability` is a Python `float` or `int` in `randomize_union()`. `bool` is rejected.
- Role in Architecture: Guards union generation configurations against non-numeric probability parameters.
  Same rule as `true_probability` of `randomize_bool`, so `none_probability=0` (never `None`) and `1` (always `None`) are valid.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(none_probability) in (float, int)` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""
