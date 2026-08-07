from typing import Any, get_origin
# Inners
from .dictionaries import GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS
from .dictionaries.base_class.RandomizersRegistry import RandomizersRegistry


def get_randomizer(
    value_type: Any = None,
    registry: RandomizersRegistry = GLOBAL_RANDOMIZERS
) -> Any:
    """Finds the corresponding randomizer generator callable for a given target data type.

    The search executes across a 5-step fallback pipeline: exact key matching,
    generic origin resolution, value-type inspection, and inheritance (subclass) lookup.

    Args:
        value_type: Data type hint, class, or object for which to find a randomizer.
        registry:

    Returns:
        Callable generator function, or None if no matching randomizer was found
        or if value_type is None.
    """

    # 1. Filter out None value
    if value_type is None:
        return None

    # 2. Direct key lookup
    if value_type in registry:
        return registry[value_type]

    # 3. Origin type lookup (for generic type hints like list[int], dict[str, Any])
    _origin = get_origin(value_type)
    if _origin is not None and _origin in registry:
        return registry[_origin]

    # 4. Value type lookup (resolves types via type(value_type))
    _value_type = type(value_type)
    if _value_type in registry:
        return registry[_value_type]

    # 5. Inheritance search (subclass lookup)
    if registry.has_subclass:
        return registry.subclass_search(value_type)

    # 6. Not found
    return None


_DESIGN_NOTES = """
# get_randomizer Function

## Conceptual Overview
- Type: Resolution Engine / Lookup Dispatcher.
- Purpose: Inspects input type hints or instance values and resolves the corresponding 
  randomizer generator callable from `GLOBAL_RANDOMIZERS`.
- Role in Architecture: Core resolution step used prior to calling `randomize()`. 
  Safe and non-throwing; returns `None` upon resolution failure.

## 5-Step Resolution Pipeline

1. **`None` Guard:** Returns `None` immediately if `value_type` is `None`.
2. **Exact Key Lookup (`value_type in GLOBAL_RANDOMIZERS`):** Checks for exact type matches 
   (e.g., `int`, `str`, `Literal['a', 'b']`, `Union[...]`).
3. **Generic Origin Resolution (`get_origin(value_type)`):** Unpacks generic container origins 
   (e.g., converting `list[int]` to origin `list`, or `dict[str, Any]` to origin `dict`) to hit container randomizers.
4. **Value Type Inspection (`type(value_type)`):** Inspects the metaclass/type of the input itself. 
   - *Design Note on Enums:* Custom Enum classes are caught at step 4 because `type(EnumClass)` evaluates to `EnumType`/`EnumMeta`, which is registered in `ALL_STRUCTURAL`. Consequently, `Enum` base classes do not need to populate `SUBCLASSES_RANDOMIZERS`.
5. **Subclass Search (`SUBCLASSES_RANDOMIZERS.search(value_type)`):** Performs linear `issubclass()` dynamic checks across user-registered base types. If `SUBCLASSES_RANDOMIZERS` is empty, this step is automatically bypassed.

## Exception-Free Contract
`get_randomizer` never raises lookup errors. If a type hint cannot be matched across all 5 steps, 
it returns `None`, allowing callers (like `randomize()`) to decide how to handle unresolvable types.
"""