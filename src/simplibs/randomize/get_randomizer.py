from typing import Any, get_origin
# Inners
from .registry.state import get_current_registry
from .tools import unwrap_annotated


def get_randomizer(
    value_type: Any = None,
) -> Any:
    """Finds the corresponding randomizer generator callable for a given target data type.

    The search executes across a multi-tier fallback pipeline: exact key matching,
    generic origin resolution, value-type inspection, and inheritance (subclass) lookup,
    utilizing the active registry context (supporting both global singleton and local overrides).

    Annotated[T, ...] is looked up as T; its metadata is ignored.

    Args:
        value_type: Data type hint, class, or object for which to find a randomizer.

    Returns:
        Callable generator function, or None if no matching randomizer was found
        or if value_type is None.
    """
    # 1. Strip Annotated metadata
    value_type = unwrap_annotated(value_type)

    # 2. Filter out None value
    if value_type is None:
        return None

    # 3. Retrieve the active registry (supporting local overrides via context or fallback)
    _RANDOMIZERS = get_current_registry()

    # 4. Direct key lookup (an unhashable value_type cannot be a key, so this step is skipped for it)
    try:
        if value_type in _RANDOMIZERS:
            return _RANDOMIZERS[value_type]
    except TypeError:
        pass

    # 5. Origin type lookup (for generic type hints like list[int], dict[str, Any])
    _origin = get_origin(value_type)
    if _origin is not None and _origin in _RANDOMIZERS:
        return _RANDOMIZERS[_origin]

    # 6. Value type lookup (resolves types via type(value_type))
    _value_type = type(value_type)
    if _value_type in _RANDOMIZERS:
        return _RANDOMIZERS[_value_type]

    # 7. Inheritance search (subclass lookup)
    if _RANDOMIZERS.has_subclasses():
        return _RANDOMIZERS.subclass_search(value_type)

    # 8. Not found
    return None


_DESIGN_NOTES = """
# get_randomizer Function

## Conceptual Overview
- Type: Resolution Engine / Lookup Dispatcher.
- Purpose: Inspects input type hints or instance values and resolves the corresponding
  randomizer generator callable using the active registry container.
- Role in Architecture: Core resolution step used prior to calling `randomize()`.
  Safe and non-throwing; returns `None` upon resolution failure.

## Active Registry Support & Mental Anchor (`_RANDOMIZERS`)
- **Dyslexia-Friendly & Visual Anchor:** The variable `_RANDOMIZERS` uses a prominent
  capitalized spelling as a mental anchor. It clearly indicates that in the vast
  majority of standard use cases, this variable resolves directly to the global
  `RANDOMIZERS` singleton.
- **Contextual Flexibility (`get_current_registry()`):** Step 3 dynamically fetches
  the active registry context via Python's `ContextVar`. This seamlessly supports
  local registry scoping (e.g., using `with LocalRegistry():`), enabling temporary
  custom randomizer overrides without modifying the global singleton space.
  Because any local registry inherits from `RegistryBase` and implements the required
  protocols (like `has_subclasses()` and `subclass_search()`), switching registries
  is entirely transparent to the resolution pipeline.

## Multi-Step Resolution Pipeline

1. **`Annotated` Unwrapping:**
   - `unwrap_annotated` turns `Annotated[T, ...]` into `T`. The metadata is ignored.

2. **`None` Guard:**
   - Returns `None` immediately if `value_type` is `None`.

3. **Active Registry Acquisition:**
   - Fetches the currently active registry instance (`_RANDOMIZERS = get_current_registry()`).

4. **Exact Key Lookup (`value_type in _RANDOMIZERS`):**
   - Checks for exact type matches (e.g., `int`, `str`, `Literal['a', 'b']`, `Union[...]`).
   - An unhashable `value_type` (e.g. the list `[int]` or the dict `{}` passed by mistake) cannot be a key. The
     resulting `TypeError` is caught and the step is skipped, so the pipeline continues with steps 5 to 7 exactly
     as it does for any other instance value.

5. **Generic Origin Resolution (`get_origin(value_type)`):**
   - Unpacks generic container origins (e.g., converting `list[int]` to origin `list`,
     or `dict[str, Any]` to origin `dict`) to hit container randomizers.

6. **Value Type Inspection (`type(value_type)`):**
   - Inspects the metaclass/type of the input itself.
   - *Design Note on Enums:* Custom Enum classes are deliberately caught here
     because `type(EnumClass)` evaluates to `EnumType`/`EnumMeta`. Consequently,
     unless a specific custom Enum is explicitly registered and overridden, subclass
     search is bypassed for it because step 6 successfully intercepts it first.

7. **Subclass Search (`_RANDOMIZERS.subclass_search(value_type)`):**
   - Finds the registered base class that is nearest in the method resolution order of `value_type`
     (the most specific registration wins, independently of the order of registration).
   - If no subclasses are registered in the active container, this step is automatically
     bypassed via `has_subclasses()`.

## Exception-Free Contract
- `get_randomizer` never raises lookup errors. If a type hint cannot be matched across
  all steps, it returns `None`, allowing callers (like `randomize()`) to decide how
  to handle unresolvable types safely. This includes unhashable input.
"""
