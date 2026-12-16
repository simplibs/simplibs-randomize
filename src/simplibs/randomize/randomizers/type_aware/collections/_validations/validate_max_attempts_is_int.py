from typing import Any
# Outers
from .....exceptions import RandomizeError


def validate_max_attempts_is_int(
    max_attempts: Any,
    type_name: str,
) -> None:
    """Validates that max_attempts is an integer."""

    if type(max_attempts) is int:
        return

    func_name = f"randomize_{type_name}"

    raise RandomizeError(
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="max_attempts",
        value=max_attempts,
        problem=f"Expected an int, but received {type(max_attempts).__name__}.",
        expected="A non-negative integer representing how many consecutive duplicate draws are tolerated.",
        how_to_fix=(
            "Ensure you pass an integer value for max_attempts.",
            f"Example: {func_name}(..., max_attempts=50)",
        ),
        context=f"Validation of 'max_attempts' parameter type in {func_name}().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_max_attempts_is_int Exception Helper

## Conceptual Overview
- Type: Conditional Type Validation Utility.
- Purpose: Enforces that `max_attempts` is strictly an `int` in the randomizers that draw unique items (`randomize_set`, `randomize_dict`).
- Role in Architecture: Shared by both consumers, therefore it lives at the root of the collections validations package
  and takes `type_name` to name the right function in the error.

## Execution Flow & Architecture

1. **Type Check:** Uses `type(max_attempts) is int`, which rejects `bool` and subclasses. Returns silently if valid.
2. **Structured Raising:** Raises a `RandomizeError` wrapping a `TypeError` with a usage example for the calling randomizer.
"""
