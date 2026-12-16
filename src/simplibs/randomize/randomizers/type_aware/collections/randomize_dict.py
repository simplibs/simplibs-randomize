import random
from typing import Any, Dict, get_origin, get_args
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
from ._validations.dict import (
    validate_dict_type_origin,
    validate_dict_type_args_len,
)


@value_type_name("dict_type")
def randomize_dict(
    dict_type: Any = dict,
    *,
    min_length: int = 1,
    max_length: int = 5,
    max_attempts: int = 50,
) -> dict[Any, Any]:
    """
    Generates a random dictionary based on a parameterized dictionary type hint.

    Args:
        dict_type: Parameterized dict type hint (e.g., dict[str, int] or dict[int, float]).
            If bare dict is passed, defaults to dict[str, str].
            Defaults to dict.
        min_length: Minimum allowable number of key-value pairs in the generated dictionary.
            Defaults to 1.
        max_length: Maximum allowable number of key-value pairs in the generated dictionary.
            Defaults to 5.
        max_attempts: Maximum number of consecutive duplicate keys tolerated before generation stops.
            The counter restarts whenever a new unique key is added. Defaults to 50.

    Returns:
        Dictionary populated with randomly generated key-value pairs matching specified types.
        Its size is between min_length and max_length.

    Raises:
        RandomizeError: With error_name RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR, when fewer than min_length unique keys could be generated.
    """
    from ....randomize import randomize

    # 1. Default fill-in
    _dict_type = dict[str, str] if dict_type in (dict, Dict) else dict_type

    # 2. Validations
    if not (
        get_origin(_dict_type) is dict
        and len(get_args(_dict_type)) == 2
        and type(min_length) is int
        and type(max_length) is int
        and type(max_attempts) is int
        and min_length >= 0
        and max_length >= 0
        and max_attempts >= 0
        and min_length <= max_length
    ):
        validate_dict_type_origin(_dict_type)
        validate_dict_type_args_len(_dict_type)
        validate_min_length_is_int(min_length, "dict")
        validate_max_length_is_int(max_length, "dict")
        validate_max_attempts_is_int(max_attempts, "dict")
        validate_min_length_is_non_negative(min_length, "dict")
        validate_max_length_is_non_negative(max_length, "dict")
        validate_max_attempts_is_non_negative(max_attempts, "dict")
        validate_min_length_le_max_length(min_length, max_length, "dict")

    # 3. Type processing
    key_type, value_type = get_args(_dict_type)

    # 4. Item type check
    validate_item_type_has_randomizer(key_type)
    validate_item_type_has_randomizer(value_type)

    # 5. Length
    target_length = random.randint(min_length, max_length)

    # 6. Calculation
    result: dict[Any, Any] = {}
    duplicates = 0

    while len(result) < target_length and duplicates <= max_attempts:
        key = randomize(key_type)
        if key in result:
            duplicates += 1
            continue
        result[key] = randomize(value_type)
        duplicates = 0

    # 7. Minimum length check
    if len(result) < min_length:
        raise_min_length_not_reached("dict", _dict_type, min_length, len(result), max_attempts)

    return result


_DESIGN_NOTES = """
# randomize_dict

## Conceptual Overview
- Type: `dict[K, V]` (Mapping of Unique Keys to Values).
- Purpose: Represents a mutable mapping adhering to the specified key and value type hints.
- Use Case: Used for generating mock records, configuration data, and JSON-like payloads.

## Purpose & Architecture
`randomize_dict` is a type-aware collective randomizer decorated with `@value_type_name("dict_type")`.
It extracts the key and value types and draws pairs through the public `randomize()` orchestrator until the
target number of unique keys is reached.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("dict_type")`.
- Default Type Fallback: If unparameterized `dict` (or `typing.Dict`) is passed, automatically defaults to `dict[str, str]`.
- Item Type Check: `validate_item_type_has_randomizer` runs for the key type and the value type on every call.
- Item Generation: Keys and values are produced by `randomize(...)`, so nested generics keep their type arguments
  (`dict[str, list[int]]`, `dict[str, dict[str, int]]`).
- Unique Keys: The key is drawn first. A key that is already present counts as a duplicate and its value is not
  generated. `max_attempts` is the number of consecutive duplicate keys tolerated; the counter restarts when a new
  key is added (same rule as `randomize_set`).
- Minimum Length: When the loop ends below `min_length`, `raise_min_length_not_reached` raises
  `RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR`. A result that is at least `min_length` but below the drawn target is valid and returned.

## Default Values & Edge Cases
- Default: `dict_type = dict` (resolved to `dict[str, str]`), `min_length = 1`, `max_length = 5`, `max_attempts = 50`.
- Zero Length (`min_length = 0`, `max_length = 0`): Returns an empty dictionary `{}`.
- Unhashable Keys (e.g. `dict[list[int], int]`): The underlying `TypeError` is reported as `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`.

## Lazy Import
- `randomize` is imported inside the function: the registry imports the randomizers, which need the orchestrator, so a top-level import would be circular.
"""
