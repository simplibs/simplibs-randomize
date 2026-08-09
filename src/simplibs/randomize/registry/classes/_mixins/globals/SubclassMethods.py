from typing import Any, TypeVar, TYPE_CHECKING
# Annotations
if TYPE_CHECKING:
    from .._protocols import RandomizersRegistryProtocol
V = TypeVar("V")


class SubclassMethods:
    """Provides subclass inheritance introspection and lookup methods.

    Enables dynamic type resolution by searching registered subclass indices
    when exact key matching fails during randomizer lookup.
    """

    def has_subclasses(
        self: "RandomizersRegistryProtocol"
    ) -> bool:
        """Checks whether any subclass mappings are registered in the registry."""
        return bool(self._subclass_index)

    def subclass_search(
        self: "RandomizersRegistryProtocol",
        value_type: Any
    ) -> V | None:
        """Looks up a randomizer registered for a base class of `value_type`.

        Args:
            value_type: Target class or type to check against registered base classes.

        Returns:
            Resolved randomizer callable if a matching base class is found, otherwise None.
        """
        if not isinstance(value_type, type):
            return None

        for base_type, randomizer in self._subclass_index.items():
            if issubclass(value_type, base_type):
                return randomizer

        return None


_DESIGN_NOTES = """
# SubclassMethods Mixin

## Conceptual Overview
- Type: Mixin Class for Inheritance-Based Resolution.
- Purpose: Implements subclass check logic (`has_subclasses`) and hierarchical type lookups (`subclass_search`) for object types.
- Role in Architecture: Forms the fallback search pipeline step in `get_randomizer()`, 
  allowing generic or custom classes to match randomizers registered under their parent classes or interfaces.

## Purpose & Architecture
- When exact type matches and generic origin lookups fail, registries can inspect whether a target type inherits from any registered base classes. 
- The `SubclassMethods` mixin encapsulates this traversal efficiently over `_subclass_index`.

## Design & Implementation Details
- **Type Guarding:** Checks `isinstance(value_type, type)` explicitly to ensure that non-class instances 
  or invalid type hints do not raise `TypeError` during `issubclass()` evaluation.
- **Short-Circuiting:** Returns `None` immediately if the subclass index is empty or if no matching base class is found.
"""