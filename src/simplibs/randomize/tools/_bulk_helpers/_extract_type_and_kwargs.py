from collections.abc import Mapping
from typing import Any
# Inners
from ._validations import raise_not_all_keys_are_str


def _extract_type_and_kwargs(
    item: Any,
) -> tuple[Any, Mapping[str, Any]]:
    """Normalizes a bulk input item into a tuple of (value_type, kwargs_mapping).

    Args:
        item: Input specification. Can be either a standalone target data type hint,
            or a 2-element tuple of (value_type, kwargs_mapping).

    Returns:
        A normalized 2-tuple containing (value_type, kwargs_dict_or_mapping).

    Raises:
        BulkRandomizerInvalidKwargsError: If kwargs is provided as a mapping
            but contains non-string parameter keys.
    """

    # 1. Detect kwargs tuple format: 2-element tuple where 2nd element is a Mapping (dict, Kwargs wrapper, etc.)
    if (
        isinstance(item, tuple)
        and len(item) == 2
        and isinstance(item[1], Mapping)
    ):

        # 1.1 Validate that all keys in the mapping are string parameter names
        if not all(isinstance(key, str) for key in item[1]):
            raise_not_all_keys_are_str(item)

        # 1.2 Return extracted type hint and keyword argument mapping
        return item[0], item[1]

    # 2. Return original item as value_type with an empty kwargs dictionary
    return item, {}


_DESIGN_NOTES = """
# extract_type_and_kwargs Function

## Conceptual Overview
- Type: Parameter Normalization Helper.
- Purpose: Normalizes input specifications for bulk processing into a standardized 2-tuple `(value_type, kwargs)`.
- Role in Architecture: Core unpacking primitive used by `process_item`, bulk processing APIs, 
  and `LocalRandomizers` methods. Re-exported publicly for external utility.

## Supported Input Syntax Formats
1. **Standalone Type Specification:** `item = int` or `item = list[str]`
   - Output: `(int, {})` or `(list[str], {})`
2. **2-Tuple with Standard Dict:** `item = (int, {"min_value": 1, "max_value": 10})`
   - Output: `(int, {"min_value": 1, "max_value": 10})`
3. **2-Tuple with Semantic `Kwargs` Wrapper:** `item = (int, Kwargs(min_value=1, max_value=10))`
   - Output: `(int, Kwargs(...))`
   - *Design Note on Mapping (`collections.abc.Mapping`) & `Kwargs` Integration:* 
     The validation checks against `collections.abc.Mapping` rather than a strict `dict`. 
     This allows any mapping type to serve as keyword arguments, including custom wrapper classes 
     like `Kwargs` from the ecosystem (which inherits from `Mapping`). While standard Python dictionaries 
     are fully sufficient and universally used for most cases, accepting a `Mapping` explicitly 
     prevents confusion and potential type ambiguity in advanced scenarios where a raw dictionary 
     might be mistaken for a literal target type hint or data structure.

## Validation Strategy
- Checks whether `isinstance(item[1], Mapping)` holds true when a 2-tuple is passed.
- Enforces strict string key constraints via `raise_not_all_keys_are_str(item)` to ensure 
  keyword arguments can be cleanly unpacked (`**kwargs`) into target randomizer callables.
"""