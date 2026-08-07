from typing import Any, Callable, get_origin, TYPE_CHECKING
# Inners
from ....dictionaries import (
    GLOBAL_RANDOMIZERS,
    SUBCLASSES_RANDOMIZERS
)
# Annotations
if TYPE_CHECKING:
    from ..LocalRandomizers import LocalRandomizers


def get_randomizer(
    self: "LocalRandomizers",
    value_type: Any,
) -> Callable[..., Any] | None:
    """Finds a randomizer generator callable within the local registry using prioritized lookup.

    Executes lookup across a 5-step resolution pipeline. At each pipeline stage, the local instance
    registry (`self`) takes precedence over global fallback registries (`GLOBAL_RANDOMIZERS`).

    Args:
        self: The local registry instance (LocalRandomizers).
        value_type: Target data type hint, class, or object for which to find a randomizer.

    Returns:
        Callable generator function, or None if resolution fails across all steps.
    """

    # 1. Filter out None value
    if value_type is None:
        return None

    # 2. Define resolution hierarchy (Local first -> Global fallback)
    registries = (self, GLOBAL_RANDOMIZERS)

    # 3. Direct key lookup (Local -> Global)
    for reg in registries:
        if value_type in reg:
            return reg[value_type]

    # 4. Origin type lookup for generic type hints (Local -> Global)
    _origin = get_origin(value_type)
    if _origin is not None:
        for reg in registries:
            if _origin in reg:
                return reg[_origin]

    # 5. Value type inspection (Local -> Global)
    _val_type = type(value_type)
    for reg in registries:
        if _val_type in reg:
            return reg[_val_type]

    # 6. Inheritance / Subclass lookup
    if isinstance(value_type, type):

        # 6.1 First scan local registry (defensive key-is-type check)
        for base_type, randomizer in self.items():
            if (
                isinstance(base_type, type)
                and issubclass(value_type, base_type)
            ):
                return randomizer

        # 6.2 Fall back to global subclass registry
        if SUBCLASSES_RANDOMIZERS:
            return SUBCLASSES_RANDOMIZERS.search(value_type)

    # 7. Not found
    return None


_DESIGN_NOTES = """
# Local get_randomizer Helper Function

## Conceptual Overview
- Type: Localized Resolution Engine / Method Helper.
- Purpose: Executes a shadow lookup resolution pipeline for `LocalRandomizers` instances.
- Role in Architecture: Intercepts lookups to prioritize local contextual overrides before falling 
  back to standard global registries (`GLOBAL_RANDOMIZERS` and `SUBCLASSES_RANDOMIZERS`).

## Architectural Separation & Design Rationale
- **Why dual `get_randomizer` implementations exist:** The global `simplibs.randomize.get_randomizer` function 
  is designed as a lightweight, clean entry point for the global registry hierarchy. Injecting scoped/local 
  context logic into the global lookup function would add unnecessary complexity and pollute its primary path.
- **Helper Delegation Pattern:** This local helper accepts `self` (`LocalRandomizers`) and encapsulates 
  interleaved resolution (checking `self` at step $N$, then `GLOBAL_RANDOMIZERS` at step $N$).
- **Namespace Safety:** Located inside the private helper subpackage `tools.local_randomizers._helpers`, 
  preventing name collisions with the global facade function.

## Interleaved 5-Step Resolution Pipeline

1. **`None` Guard:** Returns `None` immediately if `value_type` is `None`.
2. **Direct Key Lookup:** Checks `self[value_type]`, then `GLOBAL_RANDOMIZERS[value_type]`.
3. **Generic Origin Resolution:** Checks `self[get_origin(value_type)]`, then `GLOBAL_RANDOMIZERS[...]`.
4. **Value Type Inspection:** Checks `self[type(value_type)]`, then `GLOBAL_RANDOMIZERS[...]`.
5. **Subclass Search:** Scans local registry keys where `isinstance(key, type)` and `issubclass(value_type, key)`. 
   If unmatched locally, delegates to global `SUBCLASSES_RANDOMIZERS.search(value_type)`.
"""