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

        The nearest base class in the method resolution order wins, independently of the order
        in which the classes were registered: with Animal registered before Dog, a Puppy(Dog)
        gets the randomizer of Dog.

        Args:
            value_type: Target class or type to check against registered base classes.

        Returns:
            Resolved randomizer callable if a matching base class is found, otherwise None.
        """
        if not isinstance(value_type, type):
            return None

        # 1. The nearest registered base class in the MRO wins
        for base_type in value_type.__mro__:
            if base_type in self._subclass_index:
                return self._subclass_index[base_type]

        # 2. Virtual subclasses (ABC.register) are not part of the MRO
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
- **Nearest Base Wins:** Walks `value_type.__mro__` from the class itself towards `object` and returns the first class
  that is registered. The result depends only on the class hierarchy, not on the order of registration.
  (A linear scan in registration order would give a `Puppy(Dog)` the randomizer of `Animal`, if `Animal` was registered first.)
- **Virtual Subclasses:** Classes registered through `ABC.register` do not appear in the MRO. A second pass with `issubclass()`
  over the index keeps them working; it is only reached when the MRO pass found nothing.
- **Short-Circuiting:** Returns `None` immediately if the subclass index is empty or if no matching base class is found.
"""