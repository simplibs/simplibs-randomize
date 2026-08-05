import random
from typing import Any, get_origin, get_args
# Outers
from ....get_randomizer import get_randomizer
from ....tools.decorator import value_type_name
# Inners
from ._validations.set import (
    validate_set_type_origin,
    validate_set_type_args_len,
    validate_max_attempts_is_int,
    validate_max_attempts_is_non_negative,
)
from ._validations.common import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


@value_type_name("set_type")
def randomize_set(
    set_type: Any = set[str],
    *,
    min_length: int = 1,
    max_length: int = 5,
    max_attempts: int = 50,
) -> set[Any]:
    """
    Generates a random set based on a parameterized set type hint.

    Parameters:
        set_type (Any, optional):
            Parameterized set type hint (e.g., set[int] or set[str]).
            If bare set is passed, defaults to set[str].
            Defaults to set[str].
        min_length (int, optional):
            Minimum allowable number of unique items in the generated set.
            Defaults to 1.
        max_length (int, optional):
            Maximum allowable number of unique items in the generated set.
            Defaults to 5.
        max_attempts (int, optional):
            Maximum insertion attempts to fulfill target length when duplicate
            values are generated. Defaults to 50.

    Returns:
        set[Any]:
            Set populated with randomly generated unique items matching the specified type.
    """

    # 1. Doplnění defaultu
    _set_type = set[str] if set_type is set else set_type

    # 2. Validations
    if not (
        get_origin(_set_type) is set
        and len(get_args(_set_type)) == 1
        and type(min_length) is int
        and type(max_length) is int
        and type(max_attempts) is int
        and min_length >= 0
        and max_length >= 0
        and max_attempts >= 0
        and min_length <= max_length
    ):
        validate_set_type_origin(_set_type)
        validate_set_type_args_len(_set_type)
        func_name = "randomize_tuple"
        validate_min_length_is_int(min_length, func_name)
        validate_max_length_is_int(max_length, func_name)
        validate_max_attempts_is_int(max_attempts)
        validate_min_length_is_non_negative(min_length, func_name)
        validate_max_length_is_non_negative(max_length, func_name)
        validate_max_attempts_is_non_negative(max_attempts)
        validate_min_length_le_max_length(min_length, max_length, func_name)

    # 3. Type processing
    (item_type,) = get_args(_set_type)

    # 4. Randomizer
    item_randomize = get_randomizer(item_type)

    # 5. Length
    target_length = random.randint(min_length, max_length)

    # 6. Calculation
    result: set[Any] = set()
    attempts = 0

    while len(result) < target_length and attempts < max_attempts:
        result.add(item_randomize())
        attempts += 1

    return result


_DESIGN_NOTES = """
# randomize_set

## Conceptual Overview
- Type: `set[T]` (Unordered Collection of Unique Elements).
- Purpose: Represents a collection of distinct hashable items adhering to a given type hint.
- Use Case: Used for generating collections of unique IDs, tags, flags, 
  and deduplicated mock datasets.

## Purpose & Architecture
`randomize_set` is a type-aware collective randomizer decorated with `@value_type_name("set_type")`. 
It inspects generic set type hints, extracts the element type, obtains its associated 
randomizer via `get_randomizer`, and populates a Python `set` while avoiding infinite loops 
due to potential duplicate outputs.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("set_type")`, enabling central 
  `randomize()` orchestrator to pass `value_type` implicitly into `set_type`.
- Default Type Fallback: If bare `set` is provided, automatically falls back to `set[str]`.
- Retry Loop Guard (`max_attempts`): Since sets automatically reject duplicate values, 
  a `while` loop combined with `max_attempts` prevents potential infinite execution when 
  generating sets of types with narrow value domains (e.g., booleans or small enums).
- Fast-path Validation: Verifies that `_set_type` has `set` origin with 1 type argument, 
  and validates that bounds (`min_length`, `max_length`, `max_attempts`) are non-negative 
  integers satisfying `min_length <= max_length`.

## Default Values & Edge Cases
- Default: `set_type = set[str]`, `min_length = 1`, `max_length = 5`, `max_attempts = 50`.
- Collision Safety: If `max_attempts` is reached before hitting `target_length`, returns 
  the set populated up to that point without raising an error.
- Zero Length (`min_length = 0`, `max_length = 0`): Instantly returns an empty set `set()`.
"""