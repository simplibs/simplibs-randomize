from typing import Any, TypeVar, TYPE_CHECKING
# Annotations
if TYPE_CHECKING:
    from .._protocols import LocalRegistryProtocol
V = TypeVar("V")


class SubclassMethods:
    """Provides dual-layer subclass inheritance introspection and lookup methods for local registries.

    Enables dynamic type resolution by searching local subclass indices first,
    then falling back to global subclass indices when exact key matching fails.
    """

    def has_subclasses(
        self: "LocalRegistryProtocol"
    ) -> bool:
        """Checks whether any subclass mappings are registered locally or globally."""
        return (
            bool(self._local_subclass_index)
            or bool(self._global_subclass_index)
        )

    def subclass_search(
        self: "LocalRegistryProtocol",
        value_type: Any
    ) -> V | None:
        """Looks up a randomizer registered for a base class of `value_type`.

        Searches local subclass indices first, then falls back to global subclass indices.

        Args:
            value_type: Target class or type to check against registered base classes.

        Returns:
            Resolved randomizer callable if a matching base class is found, otherwise None.
        """
        if not isinstance(value_type, type):
            return None

        # Local subclasses search
        for base_type, randomizer in self._local_subclass_index.items():
            if issubclass(value_type, base_type):
                return randomizer

        # Global subclasses search
        for base_type, randomizer in self._global_subclass_index.items():
            if issubclass(value_type, base_type):
                return randomizer

        return None


_DESIGN_NOTES = """
# Local SubclassMethods Mixin

## Conceptual Overview
- Type: Mixin Class for Dual-Tier Inheritance Resolution.
- Purpose: Implements cascading subclass checks (`has_subclasses`) and hierarchical type 
  lookups (`subclass_search`) across both local and global registry layers.
- Role in Architecture: Forms the inheritance resolution step for local registries within the fallback pipeline.

## Purpose & Architecture
- `LocalRegistry` instances must support custom subclass overrides while still honoring 
  the fallback global singleton's inheritance index. 
- The `SubclassMethods` mixin implements a two-stage search: checking local overrides first, 
  and transparently cascading into global subclass mappings if no local match is found.

## Design & Implementation Details
- **Strict Ordering:** Prioritizes local subclass definitions over global ones, ensuring local modifications take precedence.
- **Safety Guard:** Verifies `isinstance(value_type, type)` to prevent `TypeError` when evaluating `issubclass()`.
"""