import random
from typing import Any, Set, get_origin, get_args
# Outers
from ....tools.decorator import value_type_name
from ..._validations import (
    validate_item_type_has_randomizer,
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)
# Inners
from ._validations import (
    raise_min_length_not_reached,
    validate_max_attempts_is_int,
    validate_max_attempts_is_non_negative,
)
from ._validations.set import (
    validate_set_type_origin,
    validate_set_type_args_len,
)


@value_type_name("set_type")
def randomize_set(
    set_type: Any = set,
    *,
    min_length: int = 1,
    max_length: int = 5,
    max_attempts: int = 50,
) -> set[Any]:
    """
    Generates a random set based on a parameterized set type hint.

    Args:
        set_type: Parameterized set type hint (e.g., set[int] or set[str]).
            If bare set is passed, defaults to set[str].
            Defaults to set.
        min_length: Minimum allowable number of unique items in the generated set.
            Defaults to 1.
        max_length: Maximum allowable number of unique items in the generated set.
            Defaults to 5.
        max_attempts: Maximum number of consecutive duplicate draws tolerated before generation stops.
            The counter restarts whenever a new unique item is added. Defaults to 50.

    Returns:
        Set populated with randomly generated unique items matching the specified type.
        Its size is between min_length and max_length.

    Raises:
        RandomizeError: With error_name RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR, when fewer than min_length unique items could be generated.
    """
    from ....randomize import randomize

    # 1. Default fill-in
    _set_type = set[str] if set_type in (set, Set) else set_type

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
        validate_min_length_is_int(min_length, "set")
        validate_max_length_is_int(max_length, "set")
        validate_max_attempts_is_int(max_attempts, "set")
        validate_min_length_is_non_negative(min_length, "set")
        validate_max_length_is_non_negative(max_length, "set")
        validate_max_attempts_is_non_negative(max_attempts, "set")
        validate_min_length_le_max_length(min_length, max_length, "set")

    # 3. Type processing
    (item_type,) = get_args(_set_type)

    # 4. Item type check
    validate_item_type_has_randomizer(item_type)

    # 5. Length
    target_length = random.randint(min_length, max_length)

    # 6. Calculation
    result: set[Any] = set()
    duplicates = 0

    while len(result) < target_length and duplicates <= max_attempts:
        item = randomize(item_type)
        if item in result:
            duplicates += 1
            continue
        result.add(item)
        duplicates = 0

    # 7. Minimum length check
    if len(result) < min_length:
        raise_min_length_not_reached("set", _set_type, min_length, len(result), max_attempts)

    return result


_DESIGN_NOTES = """
# randomize_set

## Conceptual Overview
- Type: `set[T]` (Unordered Collection of Unique Elements).
- Purpose: Represents a mutable set of unique elements adhering to a specified type hint.
- Use Case: Used for generating mock tag lists, unique identifiers, and membership data.

## Purpose & Architecture
`randomize_set` is a type-aware collective randomizer decorated with `@value_type_name("set_type")`.
It extracts the inner item type and draws items through the public `randomize()` orchestrator until the
target length of unique items is reached.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("set_type")`.
- Default Type Fallback: If unparameterized `set` (or `typing.Set`) is passed (this is also the parameter default),
  it is resolved to `set[str]`, the same way as the other collections resolve their bare type.
- Item Type Check: `validate_item_type_has_randomizer(item_type)` runs on every call.
- Item Generation: Every item is produced by `randomize(item_type)`, so nested generics keep their type arguments.
- Unique Draws: `max_attempts` is the number of consecutive duplicate draws that is tolerated. The counter restarts
  when a new unique item is added, so large sets of a wide type (e.g. `set[int]` with `min_length=500`) are
  reachable, while a type with too few values (e.g. `set[bool]` with `min_length=3`) stops after
  `max_attempts + 1` duplicates in a row.
- Minimum Length: When the loop ends below `min_length`, `raise_min_length_not_reached` raises
  `RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR`. A result that is at least `min_length` but below the drawn target is valid and returned.

## Default Values & Edge Cases
- Default: `set_type = set` (resolved to `set[str]`), `min_length = 1`, `max_length = 5`, `max_attempts = 50`.
- `max_attempts = 0`: Generation stops at the first duplicate draw.
- Unhashable Items (e.g. `set[list[int]]`): The underlying `TypeError` is reported as `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`.

## Lazy Import
- `randomize` is imported inside the function: the registry imports the randomizers, which need the orchestrator, so a top-level import would be circular.
"""
