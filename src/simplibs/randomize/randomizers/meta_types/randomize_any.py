from typing import Any
from random import choice
# Outers
from .._validations import validate_item_type_has_randomizer


def randomize_any(
    *choices: Any,
) -> Any:
    """
    Generates a random value for the Any meta-type from candidate types or example values.

    If no choices are provided, defaults to generating a string value.

    Args:
        *choices: Candidate types (int, list[int], Color, ...) or example values (5, "x") to randomly choose from.
            An example value is a pattern: randomize_any(5) generates a random int, not the number 5.

    Returns:
        Randomly generated value based on one of the selected choices.
    """
    from ...randomize import randomize

    # 1. Validation
    for item in choices:
        validate_item_type_has_randomizer(item)

    # 2. Type selection
    selected_type = choice(choices) if choices else str

    # 3. Calculation
    return randomize(selected_type)


_DESIGN_NOTES = """
# randomize_any

## Conceptual Overview
- Type: `Any` (meta-type) with optional candidate choices.
- Purpose: Generates a value of one randomly chosen candidate, or a string when no candidates are given.
- Use Case: Used for generating mock values of an unspecified type and for picking between several types.

## Design & Implementation Details
- Choice Check: `validate_item_type_has_randomizer` runs for every choice, so any type or value that
  `randomize()` can handle is accepted: plain types, parameterized generics (`list[int]`), Union types, subclasses
  and example values. Failures use the same `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR` error as `randomize()`. The earlier check required
  the exact key to be present in the registry, which rejected generics and instances.
- Example Values: A choice that is an instance works as a pattern, exactly as in `randomize(5)`: its type decides
  what is generated. `randomize_any(5)` returns a random `int`, never `5`.
- Item Generation: The selected choice is produced by `randomize(selected)`, so type arguments of generics are kept.
- Lazy Import: `randomize` is imported inside the function (circular dependency through the registry).

## Default Values & Edge Cases
- No choices: Generates a `str`.
- `Any` as a choice: Delegates back to `randomize_any()` without choices, which generates a `str`.
"""
