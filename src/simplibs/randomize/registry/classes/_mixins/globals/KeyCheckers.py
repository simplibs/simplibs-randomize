from typing import Any, TypeVar, TYPE_CHECKING
# Annotations
if TYPE_CHECKING:
    from .._protocols import RandomizersRegistryProtocol
K = TypeVar("K")


class KeyCheckers:
    """Provides introspection and inspection helpers for registry keys and layers.

    Allows inspecting keys grouped by storage tier (user overrides, subclass indices,
    and fallback defaults) as well as verifying individual override presence.
    """

    def get_default_keys(
        self: "RandomizersRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of default randomizer keys."""
        return tuple(self._default_randomizers.keys())

    def get_users_keys(
        self: "RandomizersRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of keys explicitly overridden by the user."""
        return tuple(self._user_randomizers.keys())

    def get_subclass_keys(
        self: "RandomizersRegistryProtocol"
    ) -> tuple[Any, ...]:
        """Returns a tuple of keys registered for subclass matching."""
        return tuple(self._subclass_index.keys())

    def has_user_override(
        self: "RandomizersRegistryProtocol",
        key: K
    ) -> bool:
        """Returns True if the key is explicitly overridden by user data in this registry."""
        return key in self._user_randomizers

    def get_keys_overview(
        self: "RandomizersRegistryProtocol"
    ) -> dict[str, tuple[Any, ...]]:
        """Returns an overview of keys grouped by their storage layer as tuples."""
        return {
            "user_overrides": tuple(self._user_randomizers.keys()),
            "subclass_index": tuple(self._subclass_index.keys()),
            "defaults": tuple(self._default_randomizers.keys()),
        }


_DESIGN_NOTES = """
# KeyCheckers Mixin

## Conceptual Overview
- Type: Mixin Class for Registry Introspection.
- Purpose: Provides read-only analytical methods to inspect keys across different internal 
  storage tiers (`_user_randomizers`, `_subclass_index`, and `_default_randomizers`).
- Role in Architecture: Enables debugging, diagnostics, and layer-aware key tracking for registries.

## Purpose & Architecture
- Registries handle resolution across multiple precedence layers (user overrides, subclass inheritance indices, and built-in defaults). 
- The `KeyCheckers` mixin exposes these layers clearly, allowing users or internal diagnostics to examine exactly where and how keys are bound.

## Design & Implementation Details
- **Immutable Return Types:** All collection-returning methods cast internal dictionary keys into standard `tuple[Any, ...]` objects, preventing unintended external mutation of internal indices.
- **Self Type Hinting:** Typed using `RandomizersRegistryProtocol` under `TYPE_CHECKING` guards for accurate IDE support.
"""