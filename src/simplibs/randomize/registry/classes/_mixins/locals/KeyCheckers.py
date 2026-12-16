from typing import Any, TypeVar, TYPE_CHECKING
# Annotations
if TYPE_CHECKING:
    from .._protocols import LocalRegistryProtocol
K = TypeVar("K")


class KeyCheckers:
    """Provides dual-layer introspection and inspection helpers for local registries.

    Allows inspecting keys across both local scope and global singleton fallback layers
    (local user overrides, local subclass indices, global user overrides, global subclass
    indices, and built-in defaults).
    """

    def get_default_keys(
        self: "LocalRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of default randomizer keys."""
        return tuple(self._default_randomizers.keys())

    def get_global_users_keys(
        self: "LocalRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of keys explicitly overridden in the global registry."""
        return tuple(self._global_user_randomizers.keys())

    def get_global_subclass_keys(
        self: "LocalRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of keys registered for subclass matching in the global registry."""
        return tuple(self._global_subclass_index.keys())

    def get_local_users_keys(
        self: "LocalRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of keys explicitly overridden in the local registry."""
        return tuple(self._local_user_randomizers.keys())

    def get_local_subclass_keys(
        self: "LocalRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of keys registered for subclass matching in the local registry."""
        return tuple(self._local_subclass_index.keys())

    def has_global_user_override(
        self: "LocalRegistryProtocol",
        key: K
    ) -> bool:
        """Returns True if the key is explicitly overridden by user data in the global registry."""
        return key in self._global_user_randomizers

    def has_local_user_override(
        self: "LocalRegistryProtocol",
        key: K
    ) -> bool:
        """Returns True if the key is explicitly overridden by user data in the local registry."""
        return key in self._local_user_randomizers

    def get_keys_overview(
        self: "LocalRegistryProtocol"
    ) -> dict[str, tuple[Any, ...]]:
        """Returns an overview of keys grouped by all local and global storage tiers as tuples."""
        return {
            "local_user_overrides": tuple(self._local_user_randomizers.keys()),
            "local_subclass_index": tuple(self._local_subclass_index.keys()),
            "global_user_overrides": tuple(self._global_user_randomizers.keys()),
            "global_subclass_index": tuple(self._global_subclass_index.keys()),
            "defaults": tuple(self._default_randomizers.keys()),
        }


_DESIGN_NOTES = """
# Local KeyCheckers Mixin

## Conceptual Overview
- Type: Mixin Class for Local Registry Introspection.
- Purpose: Provides analytical methods to inspect keys across both local scopes and fallback 
  global singleton layers (`_local_user_randomizers`, `_local_subclass_index`, `_global_user_randomizers`, 
  `_global_subclass_index`, and `_default_randomizers`).
- Role in Architecture: Enables comprehensive debugging, layer separation analysis, and visibility 
  into dual-tier registry lookups.

## Purpose & Architecture
- `LocalRegistry` instances maintain their own isolated overrides while delegating or mirroring 
  references to the global singleton (`RANDOMIZERS`). 
- This mixin exposes both layers explicitly, allowing precise verification of whether a key 
  resides locally or globally.

## Design & Implementation Details
- **Immutable Return Types:** All collection-returning introspection methods cast internal dictionary keys 
  into standard `tuple[Any, ...]` objects, protecting internal registry structures from external mutations.
- **Self Type Hinting:** Typed strictly using `LocalRegistryProtocol` under `TYPE_CHECKING` guards.
"""