from collections.abc import Iterable, Mapping
from typing import Any, Protocol, TypeVar, runtime_checkable
# Inners
from .RegistryBaseProtocol import RegistryBaseProtocol
# Annotations
K = TypeVar("K")
V = TypeVar("V")


@runtime_checkable
class LocalRegistryProtocol(RegistryBaseProtocol[K, V], Protocol[K, V]):
    """Protocol describing the public interface of a local randomizer registry,

    supporting local mutations with multi-tier global singleton fallback integration.
    """

    # ------------------------------------------------------------------
    # Internal Attributes
    # ------------------------------------------------------------------

    _global_user_randomizers: dict[K, V]
    _global_subclass_index: dict[K, V]
    _local_user_randomizers: dict[K, V]
    _local_subclass_index: dict[K, V]

    # ------------------------------------------------------------------
    # Key Verification & Introspection
    # ------------------------------------------------------------------

    def get_default_keys(self) -> tuple[Any, ...]: ...
    def get_global_users_keys(self) -> tuple[Any, ...]: ...
    def get_global_subclass_keys(self) -> tuple[Any, ...]: ...
    def get_local_users_keys(self) -> tuple[Any, ...]: ...
    def get_local_subclass_keys(self) -> tuple[Any, ...]: ...
    def has_global_user_override(self, key: K) -> bool: ...
    def has_local_user_override(self, key: K) -> bool: ...
    def get_keys_overview(self) -> dict[str, tuple[Any, ...]]: ...

    # --------------------------------------
    # Explicit Public Helper Interface
    # --------------------------------------

    def add(self, key: K, value: V) -> None: ...
    def add_many(self, mapping: Mapping[K, V]) -> None: ...
    def remove(self, key: K) -> V | None: ...
    def remove_many(self, keys: Iterable[K]) -> None: ...
    def reset(self) -> None: ...

    # --------------------------------------
    # Contextual API Methods
    # --------------------------------------

    def get_randomizer(self, value_type: Any = None) -> Any: ...
    def randomize(self, value_type: Any = None, **kwargs: Any) -> Any: ...
    def bulk_randomizer(self, *items: Any, get_randomizers: bool = False) -> Any: ...


_DESIGN_NOTES = """
# LocalRegistryProtocol

## Conceptual Overview
- Type: Static Typing Protocol (`typing.Protocol`).
- Purpose: Defines the structural interface contract for `LocalRegistry` instances.
- Role in Architecture: Functions as the typing blueprint for `self` inside local mixins, 
providing complete type awareness over dual-layer storage attributes (local vs. global fallback).
"""