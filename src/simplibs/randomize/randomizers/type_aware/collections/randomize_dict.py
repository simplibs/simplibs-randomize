import random
from typing import Any, get_origin, get_args
# Outers
from ....tools.decorator import value_type_name
from ..._common_validations import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)
# Inners
from ._validations.dict import (
    validate_dict_type_origin,
    validate_dict_type_agrs_len,
)


@value_type_name("dict_type")
def randomize_dict(
    dict_type: Any = dict,
    *,
    min_length: int = 1,
    max_length: int = 5,
    _registry: RandomizersRegistry = GLOBAL_RANDOMIZERS
) -> dict[Any, Any]:
    """
    Generates a random dictionary based on a parameterized dictionary type hint.

    Parameters:
        dict_type (Any, optional):
            Parameterized dict type hint (e.g., dict[str, int] or dict[int, float]).
            If bare dict is passed, defaults to dict[str, str].
            Defaults to dict.
        min_length (int, optional):
            Minimum allowable number of key-value pairs in the generated dictionary.
            Defaults to 1.
        max_length (int, optional):
            Maximum allowable number of key-value pairs in the generated dictionary.
            Defaults to 5.

    Returns:
        dict[Any, Any]:
            Dictionary populated with randomly generated key-value pairs matching specified types.
    """
    from ....get_randomizer import get_randomizer

    # 1. Doplnění defaultu
    _dict_type = dict[str, str] if dict_type is dict else dict_type

    # 2. Validations
    if not (
        get_origin(_dict_type) is dict
        and len(get_args(_dict_type)) == 2
        and type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_dict_type_origin(_dict_type)
        validate_dict_type_agrs_len(_dict_type)
        validate_min_length_is_int(min_length, "dict")
        validate_max_length_is_int(max_length, "dict")
        validate_min_length_is_non_negative(min_length, "dict")
        validate_max_length_is_non_negative(max_length, "dict")
        validate_min_length_le_max_length(min_length, max_length, "dict")

    # 3. Type processing
    key_type, value_type = get_args(_dict_type)

    # 4. Randomizers
    key_randomize = get_randomizer(key_type)
    value_randomize = get_randomizer(value_type)

    # 5. Length
    length = random.randint(min_length, max_length)

    # 6. Calculation
    return {
        key_randomize(): value_randomize()
        for _ in range(length)
    }


_DESIGN_NOTES = """
# randomize_dict

## Conceptual Overview
- Type: `dict[K, V]` (Mapping / Key-Value Collection).
- Purpose: Represents a collection of key-value pairs where keys adhere to a key type 
  hint `K` and values adhere to a value type hint `V`.
- Use Case: Used for generating mock JSON objects, configuration maps, database records, 
  and associative key-value structures.

## Purpose & Architecture
`randomize_dict` is a type-aware collective randomizer decorated with `@value_type_name("dict_type")`. 
It unpacks key and value type arguments from parameterized dictionary type hints, resolves 
their individual generators via `get_randomizer`, and constructs a Python `dict`.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("dict_type")`, enabling central 
  `randomize()` orchestrator to automatically pass target `value_type` into `dict_type`.
- Default Type Fallback: If unparameterized `dict` is passed, automatically defaults to `dict[str, str]`.
- Fast-path Validation: Ensures `_dict_type` has `dict` origin with exactly 2 type arguments, 
  and validates that length bounds are non-negative integers satisfying `min_length <= max_length`.
- Dual Generator Resolution: Unpacks `key_type, value_type = get_args(_dict_type)`, retrieves 
  generators for both using `get_randomizer()`, and constructs key-value pairs in a dictionary comprehension.

## Default Values & Edge Cases
- Default: `dict_type = dict` (resolved to `dict[str, str]`), `min_length = 1`, `max_length = 5`.
- Duplicate Keys: Dict comprehension automatically overwrites identical keys generated within 
  the loop, which may result in fewer items than `length` for small key spaces.
- Zero Length (`min_length = 0`, `max_length = 0`): Returns an empty dictionary `{}`.
"""