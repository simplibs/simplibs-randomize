from collections.abc import Iterable, Mapping
from typing import Any, Protocol, TypeVar, runtime_checkable
# Inners
from .RegistryBaseProtocol import RegistryBaseProtocol
# Annotations
K = TypeVar("K")
V = TypeVar("V")


@runtime_checkable
class RandomizersRegistryProtocol(RegistryBaseProtocol[K, V], Protocol[K, V]):
    """Protocol describing the public interface of the global randomizers registry,

    including inspection helpers, explicit manipulation helpers, and context-bound execution methods.
    """

    # ------------------------------------------------------------------
    # Internal Attributes
    # ------------------------------------------------------------------

    _user_randomizers: dict[K, V]
    _subclass_index: dict[K, V]

    # ------------------------------------------------------------------
    # Key Verification & Introspection
    # ------------------------------------------------------------------

    def get_default_keys(self) -> tuple[Any, ...]: ...
    def get_users_keys(self) -> tuple[Any, ...]: ...
    def get_subclass_keys(self) -> tuple[Any, ...]: ...
    def has_user_override(self, key: K) -> bool: ...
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
# RandomizersRegistryProtocol

## Conceptual Overview
- Type: Static Typing Protocol (`typing.Protocol`).
- Purpose: Defines the comprehensive structural interface contract for `RandomizersRegistry` instances.
- Role in Architecture: Utilized as the primary type hint for `self` within global mixins (`KeyCheckers`, `PublicHelpers`, etc.) 
to ensure full static analysis awareness of all registry attributes and methods.
"""