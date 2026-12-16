from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_tuple_fixed_shape_has_no_lengths(
    tuple_type: Any,
    min_length: Any,
    max_length: Any,
) -> None:
    """Validates that min_length and max_length are not set for a fixed-shape tuple."""

    if min_length is None and max_length is None:
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TUPLE_LENGTH_NOT_ALLOWED_ERROR",
        label="min_length / max_length",
        value=(min_length, max_length),
        problem=(
            "The tuple_type has a fixed shape, so its length is given by the type itself.",
            f"min_length ({min_length!r}) and max_length ({max_length!r}) cannot be applied to it.",
        ),
        expected="No min_length and max_length for a fixed-shape tuple such as tuple[int, str].",
        how_to_fix=(
            "Remove min_length and max_length.",
            "Or use a variable-length tuple type: tuple[int, ...]",
            "Example: randomize_tuple(tuple[int, ...], min_length=2, max_length=4)",
        ),
        context=f"Validation of length parameters for tuple type {tuple_type!r} in randomize_tuple().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_tuple_fixed_shape_has_no_lengths Exception Helper

## Conceptual Overview
- Type: Conditional Parameter Validation Utility.
- Purpose: Enforces that `min_length` and `max_length` are left unset (`None`) when `randomize_tuple()` receives
  a fixed-shape tuple type such as `tuple[int, str]`.
- Role in Architecture: A fixed shape already defines its length. Ignoring the parameters silently would hide
  a mistake, so the combination is rejected.

## Execution Flow & Architecture

1. **None Check:** Returns silently when both `min_length` and `max_length` are `None`.
2. **Structured Raising:** Otherwise raises a `RandomizeError` wrapping a `ValueError` that names the given values and
   points to `tuple[T, ...]` for variable-length tuples.
"""
