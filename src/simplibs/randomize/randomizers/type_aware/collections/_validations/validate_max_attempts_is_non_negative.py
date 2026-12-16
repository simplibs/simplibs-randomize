# Outers
from .....exceptions import RandomizeError


def validate_max_attempts_is_non_negative(
    max_attempts: int,
    type_name: str,
) -> None:
    """Validates that max_attempts is non-negative (>= 0)."""

    if max_attempts >= 0:
        return

    func_name = f"randomize_{type_name}"

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="max_attempts",
        value=max_attempts,
        problem=f"The max_attempts value {max_attempts} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_attempts value that is 0 or greater.",
        ),
        context=f"Validation of 'max_attempts' parameter bounds in {func_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_attempts_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Boundary Validation Utility.
- Purpose: Enforces that `max_attempts` is greater than or equal to `0` in `randomize_set` and `randomize_dict`.
- Role in Architecture: Shared by both consumers (see `validate_max_attempts_is_int`).

## Execution Flow & Architecture

1. **Bounds Check:** Evaluates `max_attempts >= 0`. Returns silently if valid.
2. **Structured Raising:** Raises a `RandomizeError` wrapping a `ValueError`.
"""
