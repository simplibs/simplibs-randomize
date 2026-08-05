from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_none_probability_is_float(
    none_probability: Any
) -> None:
    """Validates that none_probability is a float."""

    if type(none_probability) is float:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="none_probability",
        value=none_probability,
        problem=f"Expected a float, but received {type(none_probability).__name__}.",
        expected="A float between 0.0 and 1.0.",
        how_to_fix=(
            "Ensure you pass a float value for none_probability.",
            "Example: randomize_union(int | None, none_probability=0.3)",
        ),
        context="Validation of none_probability type in randomize_union().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_none_probability_is_float Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `none_probability` is strictly a Python `float` type in `randomize_union()`.
- Role in Architecture: Guards union generation configurations against non-float probability parameters using explicit type checks.

## Execution Flow & Architecture

1. **Type Check:** Uses strict `type(none_probability) is float` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the type check fails, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""