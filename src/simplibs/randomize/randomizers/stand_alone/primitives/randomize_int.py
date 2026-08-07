import random
# Inners
from ._validations.int import (
    validate_min_value_is_int,
    validate_max_value_is_int,
)
from ._validations.common_decimal_foat_int import (
    validate_min_value_le_max_value,
)


def randomize_int(
    *,
    min_value: int = 0,
    max_value: int = 1000
) -> int:
    """
    Generates a random integer within a specified range.

    Parameters:
        min_value (int, optional):
            Lower bound (inclusive).
            Defaults to 0.
        max_value (int, optional):
            Upper bound (inclusive).
            Defaults to 1000.

    Returns:
        int:
            Random integer from the interval [min_value, max_value].
    """

    # 1. Validations
    if not (
        type(min_value) is int
        and type(max_value) is int
        and min_value <= max_value
    ):
        validate_min_value_is_int(min_value)
        validate_max_value_is_int(max_value)
        validate_min_value_le_max_value(min_value, max_value, "int")

    # 2. Calculation
    return random.randint(min_value, max_value)


_DESIGN_NOTES = """
# randomize_int

## Conceptual Overview
- Type: `int` (Integer).
- Purpose: Represents whole numbers of arbitrary magnitude without fractional 
  parts.
- Use Case: Used for discrete counters, database IDs, index selection, 
  iteration limits, and exact quantity modeling.

## Purpose & Architecture
`randomize_int` is a stand-alone randomizer designed to generate discrete 
integers bounded within an inclusive range `[min_value, max_value]`.

## Design & Implementation Details
- Fast-path Validation: Verifies that both bounds are strictly `int` types 
  and satisfy `min_value <= max_value`. Delegates to validation functions 
  only on type mismatch or invalid ordering.
- Generation Engine: Relies on `random.randint(a, b)` which produces 
  uniformly distributed integers in the closed range `[a, b]`.

## Default Values & Edge Cases
- Default: `min_value = 0`, `max_value = 1000`.
- Equal Bounds (`min_value == max_value`): Always yields `min_value`.
- Negative Bounds: Fully supports negative integer intervals (e.g., `-100` to `-10`).
"""