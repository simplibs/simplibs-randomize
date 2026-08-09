from abc import abstractmethod
from collections.abc import MutableMapping
from typing import Any, TypeVar
# Outers
from ...randomizers import ALL_DEFAULT
# Annotations
K = TypeVar("K")
V = TypeVar("V")


class RegistryBase(MutableMapping[K, V]):
    """Base class for all randomizer registries providing shared defaults and context management."""

    def __init__(self) -> None:
        """Initializes the base registry state with default randomizers and context token stack."""
        self.__default_randomizers = ALL_DEFAULT
        self._context_tokens: list = []

    @property
    def _default_randomizers(self) -> dict:
        """Provides read-only access to the internal default randomizers dictionary."""
        return self.__default_randomizers

    # ------------------------------------------------------------------
    # Abstract Methods
    # ------------------------------------------------------------------

    @abstractmethod
    def has_subclasses(self) -> bool:
        """Checks whether any subclass mappings are registered."""
        ...

    @abstractmethod
    def subclass_search(self, value_type: Any) -> V | None:
        """Looks up a randomizer registered for a base class of `value_type`."""
        ...

    # ------------------------------------------------------------------
    # Context Management (Temporary Activation)
    # ------------------------------------------------------------------

    def __enter__(self) -> "RegistryBase":
        """Activates this registry instance in the current execution context."""
        # noinspection PyProtectedMember
        from ..state import _CURRENT_REGISTRY
        token = _CURRENT_REGISTRY.set(self)
        self._context_tokens.append(token)
        return self

    def __exit__(self, *exc_info) -> None:
        """Restores the previous registry state in the execution context."""
        # noinspection PyProtectedMember
        from ..state import _CURRENT_REGISTRY
        token = self._context_tokens.pop()
        _CURRENT_REGISTRY.reset(token)


_DESIGN_NOTES = """
# RegistryBase Class

## Conceptual Overview
- Type: Abstract Base Class (`abc.ABC` via `MutableMapping`).
- Purpose: Acts as the unified architectural foundation for both global singleton and local randomizer registries.
- Role in Architecture: Encapsulates shared defaults (`ALL_DEFAULT`), enforces common subclass lookup 
  contracts through abstract methods, and handles thread-safe context switching.

## Purpose & Architecture
- `RegistryBase` provides the core contract required by lookup engines (`get_randomizer`). 
- By inheriting from `MutableMapping`, it guarantees dict-like behavior while injecting infrastructure 
  needed for subclass inspection and temporary context binding.

## Design & Implementation Details
- **Read-Only Default Protection:** The `_default_randomizers` property shields the shared `ALL_DEFAULT` 
  dictionary from being accidentally overwritten or reassigned, especially crucial in `LocalRegistry` instances 
  that share references to global state.
- **Abstract Contracts (`has_subclasses`, `subclass_search`):** Enforces that all concrete registry variants 
  implement inheritance-aware lookup logic required by the resolution pipeline.
- **Context Manager Protocol (`__enter__`, `__exit__`):** Implements `ContextVar` token management. 
  This allows *any* registry instance (global or local) to act as a temporary context manager (`with registry:`), 
  automatically routing inner `get_randomizer()` calls to itself without modifying individual randomizer codebases.
"""