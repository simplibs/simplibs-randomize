import random
# Inners
from ._validations.bool import (
    validate_true_probability_is_numeric,
    validate_true_probability_in_range
)


def randomize_bool(
    *,
    true_probability: float | int = 0.5
) -> bool:
    """
    Generates a random boolean value.

    Args:
        true_probability: Probability of returning True (0 to 1, e.g. 0.25, or 0 and 1 for never and always).
            Defaults to 0.5.

    Returns:
        Random True or False.
    """

    # 1. Validations
    if not (
        type(true_probability) in (float, int)
        and 0.0 <= true_probability <= 1.0
    ):
        validate_true_probability_is_numeric(true_probability)
        validate_true_probability_in_range(true_probability)

    # 2. Calculation
    return random.random() < true_probability


_DESIGN_NOTES = """
# randomize_bool

## Conceptual Overview
- Type: `bool` (Boolean).
- Purpose: Represents a binary truth value 
  (`True` / `1` or `False` / `0`).
- Use Case: Used for flow control, state flags, 
  conditional toggles, or probabilistic decisions.

## Purpose & Architecture
`randomize_bool` is a stand-alone randomizer designed 
to generate boolean values with customizable weighted 
probability.

## Design & Implementation Details
- Fast-path Validation: Standard calls with a valid `float` or `int` 
  (not `bool`) in range `0–1` bypass validation function calls. 
  If check fails, explicit validators handle exception raising.
- Mathematical Mechanism: Employs `random.random() < true_probability`. 
  Since `random.random()` yields numbers in range `[0.0, 1.0)`, 
  the strict less-than comparison guarantees precise 
  probability distribution.

## Default Values & Edge Cases
- Default: `true_probability = 0.5` (fair coin toss).
- Edge Case `1.0` (or `1`): Always yields `True`.
- Edge Case `0.0` (or `0`): Always yields `False`.
"""