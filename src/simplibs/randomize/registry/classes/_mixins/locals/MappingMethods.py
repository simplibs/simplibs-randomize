from typing import Any, TypeVar, TYPE_CHECKING
from simplibs.sentinels import UNSET
# Outers
from .._validations import raise_pop_key_not_found
# Annotations
if TYPE_CHECKING:
    from .._protocols import LocalRegistryProtocol
K = TypeVar("K")
V = TypeVar("V")


class MappingMethods:
    """Implements standard `MutableMapping` methods for local registries.

    Provides isolated registry implementations of `clear()` and `pop()` operations,
    ensuring mutations affect only local overrides without touching global or default tiers.
    """

    def clear(
        self: "LocalRegistryProtocol"
    ) -> None:
        """Removes all local overrides. The global and default fallback chains are left untouched."""
        self._local_user_randomizers.clear()
        self._local_subclass_index.clear()

    def pop(
        self: "LocalRegistryProtocol",
        key: K,
        default: Any = UNSET
    ) -> V:
        """Removes a local override and returns its value.

        Only overrides can be popped. A key that belongs to the built-in defaults is not an override,
        so popping it behaves like popping a missing key: without `default` it raises, with `default`
        the default is returned and nothing is removed.

        Args:
            key: Target key to pop from the local registry.
            default: Optional fallback value if the key is missing.

        Returns:
            The associated randomizer callable or default value.

        Raises:
            KeyError: If the key is not found locally and no default is provided.
        """
        try:
            value = self[key]
            del self[key]
            return value
        except KeyError:
            if default is UNSET:
                raise_pop_key_not_found(key)
            return default


_DESIGN_NOTES = """
# Local MappingMethods Mixin

## Conceptual Overview
- Type: Mixin Class for Local Mapped Operations.
- Purpose: Implements derived `MutableMapping` methods (`clear()` and `pop()`) restricted to local registry scopes.
- Role in Architecture: Complements local `MappingDunders` by handling local batch clearance 
  and item popping without interfering with the global singleton or built-in defaults.

## Purpose & Architecture
- When clearing or popping items from a `LocalRegistry`, operations must exclusively target 
  local dictionaries (`_local_user_randomizers` and `_local_subclass_index`). 
- Global overrides and default randomizers must remain protected from local cleanups.

## Design & Implementation Details
- **Local Isolation (`clear()`):** Clears strictly local user dictionaries and subclass indexes, 
  leaving global fallback structures completely untouched.
- **Sentinel Default Handling (`pop()`):** Leverages `UNSET` sentinel checking to distinguish 
  between an explicit `None` default argument and a missing default value during exception handling.
"""