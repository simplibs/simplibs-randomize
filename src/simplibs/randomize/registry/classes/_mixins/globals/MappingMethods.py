from typing import Any, TypeVar, TYPE_CHECKING
from simplibs.sentinels import UNSET
# Outers
from .._validations import raise_pop_key_not_found
# Annotations
if TYPE_CHECKING:
    from .._protocols import RandomizersRegistryProtocol
K = TypeVar("K")
V = TypeVar("V")


class MappingMethods:
    """Implements standard `MutableMapping` methods built upon core dunders.

    Provides registry-safe implementations of `clear()` and `pop()` operations,
    ensuring proper cache resetting and sentinel-based default handling.
    """

    def clear(
        self: "RandomizersRegistryProtocol"
    ) -> None:
        """Removes all local overrides. The fallback chain is left untouched."""
        self._user_randomizers.clear()
        self._subclass_index.clear()

    def pop(
        self: "RandomizersRegistryProtocol",
        key: K,
        default: Any = UNSET
    ) -> V:
        """Removes a local override and returns its value.

        Only overrides can be popped. A key that belongs to the built-in defaults is not an override,
        so popping it behaves like popping a missing key: without `default` it raises, with `default`
        the default is returned and nothing is removed.

        Args:
            key: Target key to pop from the registry.
            default: Optional fallback value if the key is missing.

        Returns:
            The associated randomizer callable or default value.

        Raises:
            KeyError: If the key is not found and no default is provided.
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
# MappingMethods Mixin

## Conceptual Overview
- Type: Mixin Class for Mapped Operations.
- Purpose: Implements derived `MutableMapping` methods (`clear()` and `pop()`) tailored for registry semantics.
- Role in Architecture: Complements `MappingDunders` by handling multi-tier removal and clearance logic 
  without disturbing system-wide defaults.

## Purpose & Architecture
- When clearing or popping from a registry, operations must target user overrides and subclass caches 
  (`_user_randomizers`, `_subclass_index`) without wiping out built-in default randomizers. 
- The `MappingMethods` mixin guarantees this isolation.

## Design & Implementation Details
- **Safe Clearing (`clear()`):** Clears only user-defined dictionaries, leaving system defaults intact.
- **Sentinel Default Handling (`pop()`):** Uses `UNSET` sentinel values to differentiate between 
  an explicitly passed `None` default and the total absence of a default argument, mirroring standard built-in dict behavior.
"""