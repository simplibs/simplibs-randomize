from collections.abc import Iterator
from typing import Any, TypeVar, TYPE_CHECKING
# Outers
from .._validations import (
    validate_key_is_none,
    validate_value_is_not_callable,
    validate_key_is_from_globals,
    validate_key_is_from_defaults,
    raise_key_not_found
)
# Annotations
if TYPE_CHECKING:
    from .._protocols import LocalRegistryProtocol
K = TypeVar("K")
V = TypeVar("V")


class MappingDunders:
    """Implements cascading multi-tier `MutableMapping` dunder protocols for local registries.

    Handles dictionary-like item assignment, retrieval, deletion, membership testing,
    iteration, and length calculation across local overrides, global user overrides,
    and system default randomizers.
    """

    def __setitem__(
        self: "LocalRegistryProtocol",
        key: K,
        value: V
    ) -> None:
        """Stores the key-value pair after input validation into local storage.

        Args:
            key: Data type or lookup key to register under.
            value: Generator callable for randomizing values.

        Raises:
            ValueError: If the key is invalid or value is not callable.
        """
        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self._local_user_randomizers[key] = value
        if isinstance(key, type):
            self._local_subclass_index[key] = value

    def __delitem__(
        self: "LocalRegistryProtocol",
        key: K
    ) -> None:
        """Removes a local override for the given key.

        Args:
            key: Target key to remove.

        Raises:
            KeyError: If the key is not present in local user randomizers.
        """
        if key not in self._local_user_randomizers:
            validate_key_is_from_globals(key)
            validate_key_is_from_defaults(key)
            raise_key_not_found(key)

        self._local_user_randomizers.pop(key, None)
        self._local_subclass_index.pop(key, None)

    def __getitem__(
        self: "LocalRegistryProtocol",
        key: K
    ) -> V:
        """Returns the registered generator callable for the given key across tiers.

        Searches local overrides first, then global user overrides, and finally defaults.

        Args:
            key: Target key to look up.

        Returns:
            Resolved generator callable.

        Raises:
            KeyError: If the key is not found in any storage tier.
        """
        if key in self._local_user_randomizers:
            return self._local_user_randomizers[key]
        if key in self._global_user_randomizers:
            return self._global_user_randomizers[key]
        if key in self._default_randomizers:
            return self._default_randomizers[key]
        raise_key_not_found(key)
        return None

    def __contains__(
        self: "LocalRegistryProtocol",
        key: object
    ) -> bool:
        """Checks whether the key exists in local overrides, global overrides, or defaults."""
        return (
            key in self._local_user_randomizers
            or key in self._global_user_randomizers
            or key in self._default_randomizers
        )

    def __iter__(
        self: "LocalRegistryProtocol"
    ) -> Iterator[K]:
        """Yields all resolvable keys, prioritizing local then global overrides before defaults."""
        seen: set[K] = set()
        for key in self._local_user_randomizers:
            seen.add(key)
            yield key

        for key in self._global_user_randomizers:
            if key not in seen:
                seen.add(key)
                yield key

        for key in self._default_randomizers:
            if key not in seen:
                seen.add(key)
                yield key

    def __len__(
        self: "LocalRegistryProtocol"
    ) -> int:
        """Returns the total number of resolvable, deduplicated keys across all layers."""
        return len(
            set(self._local_user_randomizers) |
            set(self._global_user_randomizers) |
            set(self._default_randomizers)
        )


_DESIGN_NOTES = """
# Local MappingDunders Mixin

## Conceptual Overview
- Type: Mixin Class for Multi-Tier Mapping Protocol Implementation.
- Purpose: Implements cascading Python `MutableMapping` dunder methods (`__setitem__`, `__getitem__`, 
  `__delitem__`, `__contains__`, `__iter__`, `__len__`) for local registry isolation.
- Role in Architecture: Orchestrates three-tier resolution precedence: local user overrides first, 
  global singleton overrides second, and built-in defaults last.

## Purpose & Architecture
- `LocalRegistry` instances allow isolated mutations without polluting the global state, 
  while still inheriting access to both global custom overrides and default randomizers. 
- The `MappingDunders` mixin implements this lookup chain cleanly.

## Design & Implementation Details
- **Precedence Hierarchy:** Item retrieval (`__getitem__`), membership testing (`__contains__`), 
  and iteration (`__iter__`) strictly follow the order: `local_user` -> `global_user` -> `defaults`.
- **Write Isolation (`__setitem__`, `__delitem__`):** All write operations and deletions strictly 
  target local dictionaries (`_local_user_randomizers` and `_local_subclass_index`), keeping global 
  state safe from local modifications.
"""