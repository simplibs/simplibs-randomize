from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_true_probability_is_numeric(
    true_probability: Any
) -> None:
    """Validates that true_probability is a float or an int."""

    if type(true_probability) in (float, int):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="true_probability",
        value=true_probability,
        problem=f"Expected a float or an int, but received {type(true_probability).__name__}.",
        expected="A number between 0 and 1 (e.g., 0.5, 0.8, 0 or 1).",
        how_to_fix=(
            "Ensure you pass a number for the probability constraint.",
            "Example: randomize_bool(true_probability=0.75)",
        ),
        context="Validation of 'true_probability' parameter type in randomize_bool().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_true_probability_is_numeric Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `true_probability` is a Python `float` or `int`. `bool` is rejected, because `type(True)` is `bool`.
- Role in Architecture: Guards `randomize_bool()` parameter type consistency. The rule is the same as for the bounds of
  `randomize_float` and `randomize_decimal` and for `none_probability` of `randomize_union`: a real number is an `int` or a `float`.
  `true_probability=1` and `true_probability=0` are therefore valid, as the always-true and always-false cases.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(true_probability) in (float, int)` to evaluate compliance. Returns if correct.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""
