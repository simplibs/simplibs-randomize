from collections.abc import Iterator
from typing import TypeVar, TYPE_CHECKING
# Outers
from .._validations import (
    validate_key_is_none,
    validate_value_is_not_callable,
    validate_key_is_from_defaults,
    raise_key_not_found
)
# Annotations
if TYPE_CHECKING:
    from .._protocols import RandomizersRegistryProtocol
K = TypeVar("K")
V = TypeVar("V")


class MappingDunders:
    """Implements core `MutableMapping` dunder protocols for registry instances.

    Handles dictionary-like item assignment, retrieval, deletion, membership testing,
    iteration, and length calculation across user overrides and default randomizers.
    """

    def __setitem__(
        self: "RandomizersRegistryProtocol",
        key: K,
        value: V
    ) -> None:
        """Stores the key-value pair after input validation.

        Args:
            key: Data type or lookup key to register under.
            value: Generator callable for randomizing values.

        Raises:
            ValueError: If the key is invalid or value is not callable.
        """
        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self._user_randomizers[key] = value
        if isinstance(key, type):
            self._subclass_index[key] = value

    def __delitem__(
        self: "RandomizersRegistryProtocol",
        key: K
    ) -> None:
        """Removes a local override for the given key.

        Args:
            key: Target key to remove.

        Raises:
            KeyError: If the key is not present in local user randomizers or defaults.
        """
        if key not in self._user_randomizers:
            validate_key_is_from_defaults(key)
            raise_key_not_found(key)

        self._user_randomizers.pop(key, None)
        self._subclass_index.pop(key, None)

    def __getitem__(
        self: "RandomizersRegistryProtocol",
        key: K
    ) -> V:
        """Returns the registered generator callable for the given key.

        Args:
            key: Target key to look up.

        Returns:
            Resolved generator callable.

        Raises:
            KeyError: If the key is not found in user overrides or defaults.
        """
        if key in self._user_randomizers:
            return self._user_randomizers[key]
        if key in self._default_randomizers:
            return self._default_randomizers[key]
        raise_key_not_found(key)
        return None

    def __contains__(
        self: "RandomizersRegistryProtocol",
        key: object
    ) -> bool:
        """Checks whether the key exists in user overrides or default randomizers."""
        return (
            key in self._user_randomizers
            or key in self._default_randomizers
        )

    def __iter__(
        self: "RandomizersRegistryProtocol"
    ) -> Iterator[K]:
        """Yields all resolvable keys, prioritizing user overrides first."""
        seen: set[K] = set()
        for key in self._user_randomizers:
            seen.add(key)
            yield key

        for key in self._default_randomizers:
            if key not in seen:
                seen.add(key)
                yield key

    def __len__(
        self: "RandomizersRegistryProtocol"
    ) -> int:
        """Returns the total number of resolvable, deduplicated keys."""
        return len(
            set(self._user_randomizers) |
            set(self._default_randomizers)
        )


_DESIGN_NOTES = """
# MappingDunders Mixin

## Conceptual Overview
- Type: Mixin Class for Mapping Protocol Implementation.
- Purpose: Implements the core Python `MutableMapping` dunder methods (`__setitem__`, `__getitem__`, 
  `__delitem__`, `__contains__`, `__iter__`, `__len__`) required for dictionary behavior.
- Role in Architecture: Forms the underlying lookup and mutation engine for registries, 
  seamlessly combining user overrides with fallback default randomizers.

## Purpose & Architecture
- Registries act as drop-in dictionary replacements. 
- The `MappingDunders` mixin ensures that lookups check user overrides first before falling back 
  to defaults, while item assignment automatically indexes classes for subclass inheritance lookups.

## Design & Implementation Details
- **Dual Indexing on Assignment (`__setitem__`):** Validates input parameters and indexes keys 
  that are classes into `_subclass_index` to support inheritance-based searches.
- **Precedence Iteration (`__iter__`, `__len__`):** Deduplicates keys across layers while strictly 
  prioritizing user-defined overrides over system defaults.
"""