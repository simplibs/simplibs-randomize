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

        The nearest base class in the method resolution order wins. A local registration overrides
        a global one only for the same class; a nearer global base is not overridden by a more distant
        local base.

        Args:
            value_type: Target class or type to check against registered base classes.

        Returns:
            Resolved randomizer callable if a matching base class is found, otherwise None.
        """
        if not isinstance(value_type, type):
            return None

        # 1. The nearest registered base class in the MRO wins; on the same class, local beats global
        for base_type in value_type.__mro__:
            if base_type in self._local_subclass_index:
                return self._local_subclass_index[base_type]
            if base_type in self._global_subclass_index:
                return self._global_subclass_index[base_type]

        # 2. Virtual subclasses (ABC.register) are not part of the MRO: local first, then global
        for base_type, randomizer in self._local_subclass_index.items():
            if issubclass(value_type, base_type):
                return randomizer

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
- **Nearest Base Wins:** Walks `value_type.__mro__` from the class itself towards `object`. For every class the local index is
  checked first and the global index second. Specificity decides first and the layer only breaks a tie on the same class:
  a local `Animal` does not override a global `Dog` for a `Puppy(Dog)`, but a local `Dog` overrides a global `Dog`.
- **Virtual Subclasses:** Classes registered through `ABC.register` do not appear in the MRO. A second pass with `issubclass()`
  (local index first, then global) keeps them working; it is only reached when the MRO pass found nothing.
- **Safety Guard:** Verifies `isinstance(value_type, type)` to prevent `TypeError` when evaluating `issubclass()`.
"""