from abc import abstractmethod
from collections.abc import Mapping, MutableMapping
from contextvars import ContextVar
from typing import Any, TypeVar
# Outers
from ...randomizers import ALL_DEFAULT
# Annotations
K = TypeVar("K")
V = TypeVar("V")


class RegistryBase(MutableMapping[K, V]):
    """Base class for all randomizer registries providing shared defaults and context management."""

    def __init__(self) -> None:
        """Initializes the base registry state with default randomizers and the per-context activation frame."""
        self.__default_randomizers = ALL_DEFAULT
        self._context_frames: ContextVar[list] = ContextVar("simplibs_randomize_registry_frame")

    @property
    def _default_randomizers(self) -> Mapping:
        """Provides read-only access to the default randomizers (a read-only mapping)."""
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
        from ..state import CURRENT_REGISTRY
        frame = [CURRENT_REGISTRY.set(self), None]
        frame[1] = self._context_frames.set(frame)
        return self

    def __exit__(self, *exc_info) -> None:
        """Restores the previous registry state in the execution context."""
        from ..state import CURRENT_REGISTRY
        frame = self._context_frames.get()
        CURRENT_REGISTRY.reset(frame[0])
        self._context_frames.reset(frame[1])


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
- **Read-Only Default Protection:** `ALL_DEFAULT` is a `MappingProxyType`, and the `_default_randomizers` property
  exposes it as a read-only `Mapping`. It cannot be changed through any registry, which is crucial for `LocalRegistry`
  instances that share the reference to this global state.
- **Abstract Contracts (`has_subclasses`, `subclass_search`):** Enforces that all concrete registry variants 
  implement inheritance-aware lookup logic required by the resolution pipeline.
- **Context Manager Protocol (`__enter__`, `__exit__`):** Implements `ContextVar` token management. 
  This allows *any* registry instance (global or local) to act as a temporary context manager (`with registry:`), 
  automatically routing inner `get_randomizer()` calls to itself without modifying individual randomizer codebases.
- **Per-Context Activation Frame:** The token needed to restore the previous registry is kept in a `ContextVar`
  of the instance (`_context_frames`), not in a list shared by everybody. A frame holds the token of the active registry
  and the token of that variable itself, and is created by `__enter__` and consumed by `__exit__` in the same context.
  Because of that, one instance can safely be entered by several threads or asyncio tasks at once and left in any order
  (a shared list would give the token of a different task and `ContextVar.reset()` would raise `ValueError`).
  Resetting the variable's own token also removes the frame from the context, so nothing accumulates.

## Lazy Import
- `CURRENT_REGISTRY` is imported inside `__enter__` and `__exit__`: the `state` package refers to `RegistryBase` (for type checking), so a top-level import would be circular.
"""