from collections.abc import (
    ItemsView,
    Iterator,
    KeysView,
    Mapping,
    ValuesView,
)
from contextvars import ContextVar
from typing import Any, Protocol, TypeVar, runtime_checkable, Self

K = TypeVar("K")
V = TypeVar("V")


@runtime_checkable
class RegistryBaseProtocol(Protocol[K, V]):
    """Protocol describing the public interface of a randomizer registry base,

    including mapping protocols, abstract contracts, and context manager support.
    """

    # ------------------------------------------------------------------
    # Internal Attributes
    # ------------------------------------------------------------------

    _default_randomizers: Mapping[K, V]
    _context_frames: ContextVar[list]

    # ------------------------------------------------------------------
    # Mapping / MutableMapping Interface (Core)
    # ------------------------------------------------------------------

    def __setitem__(self, key: K, value: V) -> None: ...
    def __delitem__(self, key: K) -> None: ...
    def __getitem__(self, key: K) -> V: ...
    def __contains__(self, key: object) -> bool: ...
    def __iter__(self) -> Iterator[K]: ...
    def __len__(self) -> int: ...

    # ------------------------------------------------------------------
    # MutableMapping Inherited Mixin Methods (Explicitly Declared)
    # ------------------------------------------------------------------

    def get(self, key: K, default: V | None = ...) -> V | None: ...
    def keys(self) -> KeysView[K]: ...
    def values(self) -> ValuesView[V]: ...
    def items(self) -> ItemsView[K, V]: ...
    def update(self, other: Mapping[K, V] = ..., /, **kwargs: V) -> None: ...
    def setdefault(self, key: K, default: V | None = ...) -> V: ...
    def popitem(self) -> tuple[K, V]: ...

    def clear(self) -> None: ...
    def pop(self, key: K, default: Any = ...) -> V: ...

    # ------------------------------------------------------------------
    # Extra API
    # ------------------------------------------------------------------

    def has_subclasses(self) -> bool: ...
    def subclass_search(self, value_type: Any) -> V | None: ...

    # ------------------------------------------------------------------
    # Context Manager Protocol for Temporary Activation
    # ------------------------------------------------------------------

    def __enter__(self) -> Self: ...
    def __exit__(self, *exc_info) -> None: ...


_DESIGN_NOTES = """
# RegistryBaseProtocol

## Conceptual Overview
- Type: Static Typing Protocol (`typing.Protocol`).
- Purpose: Defines the structural interface contract for registry base classes.
- Role in Architecture: Serves as the typing foundation used across mixins and classes to ensure 
structural subtyping compatibility and type safety for base registry operations.
"""