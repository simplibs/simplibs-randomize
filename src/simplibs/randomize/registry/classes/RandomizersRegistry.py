from typing import TypeVar
# Inners
from ._mixins.commons import PublickHelpers, ContextualApi
from ._mixins.globals import MappingMethods, MappingDunders, SubclassMethods, KeyCeckers
from .RegistryBase import RegistryBase
# Annotations
K = TypeVar("K")
V = TypeVar("V")


class RandomizersRegistry(
    MappingDunders,                 # Core MutableMapping dunder protocols (__getitem__, __setitem__, ...)
    MappingMethods,                 # Derived mapping operations built on dunders (clear, pop)
    SubclassMethods,                # Inheritance inspection and type hierarchy searches (subclass_search, has_subclasses)
    KeyCeckers,                     # Read-only introspection of keys across storage layers
    PublickHelpers,                 # High-level user interface actions (add, remove, reset)
    ContextualApi,                  # Context-bound execution wrappers for randomizer functions
    RegistryBase[K, V],             # Shared base class providing defaults and context manager support
):
    """Registry mapping types or hashable keys to randomizer generator callables.

    Acts as the global singleton registry holding user overrides, subclass indices,
    and system-wide fallback default randomizers.
    """

    def __init__(
        self,
    ) -> None:
        """Initializes the randomizers registry with empty user override dictionaries and subclass indexes."""
        super().__init__()
        self.__user_randomizers: dict[K, V] = {}
        self.__subclass_index: dict[K, V] = {}

    @property
    def _user_randomizers(self) -> dict:
        """Provides read-only access to the internal user randomizers dictionary."""
        return self.__user_randomizers

    @property
    def _subclass_index(self) -> dict:
        """Provides read-only access to the internal subclass index dictionary."""
        return self.__subclass_index

    def __repr__(self) -> str:
        """Returns a concise string representation of the registry state."""
        return (
            f"{type(self).__name__}("
            f"own_overrides={len(self._user_randomizers)}, "
            f"subclasses={len(self._subclass_index)}, "
            f"defaults_count={len(self._default_randomizers)}"
            f")"
        )


_DESIGN_NOTES = """
# RandomizersRegistry Class

## Conceptual Overview
- Type: Concrete Global Registry Class.
- Purpose: Serves as the primary container for mapping data types and keys to randomizer callables, 
  operating as the global system singleton (`RANDOMIZERS`).
- Role in Architecture: Unifies core mapping protocols, introspection mixins, subclass searching, 
  and high-level helper functions into a cohesive, production-ready registry implementation.

## Purpose & Architecture
- `RandomizersRegistry` implements a modular architecture using mixin classes. 
- By splitting concerns into dedicated mixins (`MappingDunders`, `SubclassMethods`, `KeyCeckers`, 
  `PublickHelpers`, and `ContextualApi`), the codebase remains clean, highly testable, and strictly organized.

## Design & Implementation Details
- **Encapsulated State (`_user_randomizers`, `_subclass_index`):** Protected via read-only properties 
  to prevent accidental reassignments while allowing internal mutations.
- **Multi-Layer Lookup:** Seamlessly coordinates between explicit user overrides, inheritance-based 
  subclass matching, and built-in system defaults (`ALL_DEFAULT`).
"""