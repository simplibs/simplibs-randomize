from typing import TypeVar
# Inners
from ._mixins.commons import PublicHelpers, ContextualApi
from ._mixins.locals import MappingMethods, MappingDunders, SubclassMethods, KeyCheckers
from .RegistryBase import RegistryBase
# Annotations
K = TypeVar("K")
V = TypeVar("V")


class LocalRegistry(
    MappingDunders,                 # Core MutableMapping dunder protocols with multi-tier fallback
    MappingMethods,                 # Derived local mapping operations built on dunders (clear, pop)
    SubclassMethods,                # Cascading inheritance inspection across local and global layers
    KeyCheckers,                     # Read-only dual-layer introspection of keys and storage tiers
    PublicHelpers,                 # High-level user interface actions for local scopes (add, remove, reset)
    ContextualApi,                  # Context-bound execution wrappers for randomizer functions
    RegistryBase[K, V],             # Shared base class providing defaults and context manager support
):
    """Isolated local registry mapping types or keys to randomizers with global fallback support.

    Allows temporary or scoped overriding of randomizers without polluting the global singleton state,
    while maintaining transparent access to global custom overrides and system defaults.
    """

    def __init__(
        self,
    ) -> None:
        """Initializes the local registry, linking to the global singleton while creating isolated local storage."""
        super().__init__()
        from ..RANDOMIZERS import RANDOMIZERS
        self.__global_user_randomizers: dict = RANDOMIZERS._user_randomizers
        self.__global_subclass_index: dict = RANDOMIZERS._subclass_index
        self._local_user_randomizers: dict = {}
        self._local_subclass_index: dict = {}

    @property
    def _global_user_randomizers(self) -> dict:
        """Provides read-only access to the linked global user randomizers dictionary."""
        return self.__global_user_randomizers

    @property
    def _global_subclass_index(self) -> dict:
        """Provides read-only access to the linked global subclass index dictionary."""
        return self.__global_subclass_index

    def __repr__(self) -> str:
        """Returns a concise string representation of the local and global registry state counts."""
        return (
            f"{type(self).__name__}("
            f"local_overrides={len(self._local_user_randomizers)}, "
            f"local_subclasses={len(self._local_subclass_index)}, "
            f"global_overrides={len(self._global_user_randomizers)}, "
            f"global_subclasses={len(self._global_subclass_index)}, "
            f"defaults_count={len(self._default_randomizers)}"
            f")"
        )


_DESIGN_NOTES = """
# LocalRegistry Class

## Conceptual Overview
- Type: Concrete Local Scoped Registry Class.
- Purpose: Provides isolated registry scoping, enabling users to register custom randomizers 
  locally without affecting the global `RANDOMIZERS` singleton.
- Role in Architecture: Combines local mixins with references to global dictionaries, 
  implementing a multi-tier precedence lookup chain (`local_user` -> `global_user` -> `defaults`).

## Purpose & Architecture
- `LocalRegistry` solves the problem of concurrent or test-isolated randomizer adjustments. 
- It lets developers safely override behavior locally either via context managers or direct instance methods.

Usage Example:
```python
# Global usage — operates as usual
value = randomize(dict[str, int])

# Local usage — two equivalent variants
with LocalRegistry() as reg:
    reg.add(MyType, my_randomizer)
    value = randomize(dict[str, MyType])   # Module function, works via active context

reg = LocalRegistry()
reg.add(MyType, my_randomizer)
value = reg.randomize(dict[str, MyType])   # Instance method, manages `with` automatically

```

## Design & Implementation Details

* **State Isolation:** Mutative operations target exclusively local dictionaries
(`_local_user_randomizers` and `_local_subclass_index`).
* **Global Fallback Link:** References `RANDOMIZERS` user dictionaries and subclass indexes
via read-only properties, ensuring read-access cascades into global overrides seamlessly.

## Lazy Import
- `RANDOMIZERS` is imported inside `__init__`: the module of the singleton creates a `RandomizersRegistry` from this package, so a top-level import of the singleton would be circular.
"""