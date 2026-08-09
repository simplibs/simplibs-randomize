from collections.abc import Mapping, Iterable
from typing import TypeVar, TYPE_CHECKING
# Annotations
if TYPE_CHECKING:
    from .._protocols import RandomizersRegistryProtocol
K = TypeVar("K")
V = TypeVar("V")


class PublickHelpers:
    """Provides high-level public helper methods for managing registry entries.

    Acts as an ergonomic wrapper around lower-level dictionary and mapping operations
    (`__setitem__`, `update`, `pop`, `clear`) for adding, removing, and resetting randomizers.
    """

    def add(
        self: "RandomizersRegistryProtocol",
        key: K,
        value: V
    ) -> None:
        """Adds a new randomizer to the registry (bracket notation alias).

        Args:
            key: Data type or lookup key to register the randomizer under.
            value: Generator callable returning values.

        Returns:
            None.
        """
        self[key] = value

    def add_many(
        self: "RandomizersRegistryProtocol",
        mapping: Mapping[K, V]
    ) -> None:
        """Adds multiple randomizers at once from a provided dictionary or mapping.

        Args:
            mapping: Dictionary or Mapping of (key, generator) pairs.

        Returns:
            None.
        """
        self.update(mapping)

    def remove(
        self: "RandomizersRegistryProtocol",
        key: K
    ) -> V | None:
        """Removes a specified key from the registry and returns its randomizer.

        Args:
            key: Data type or lookup key to be removed.

        Returns:
            The previously registered callable, or None if the key was not found.
        """
        return self.pop(key, None)

    def remove_many(
        self: "RandomizersRegistryProtocol",
        keys: Iterable[K]
    ) -> None:
        """Removes multiple keys from the registry in batch.

        Silently skips any keys that do not exist in the registry.

        Args:
            keys: Collection or iterable of keys to remove.

        Returns:
            None.
        """
        for key in keys:
            self.pop(key, None)

    def reset(
        self: "RandomizersRegistryProtocol"
    ) -> None:
        """Removes all registered entries, completely clearing the registry.

        Returns:
            None.
        """
        self.clear()


_DESIGN_NOTES = """
# PublickHelpers Mixin

## Conceptual Overview
- Type: Mixin Class for Registry Management Helpers.
- Purpose: Exposes explicit, human-friendly public methods (`add`, `add_many`, `remove`, `remove_many`, `reset`) on randomizer registries.
- Role in Architecture: Serves as the top-level user-facing interface layer that wraps standard Python 
  `MutableMapping` dunders and methods into domain-specific actions.

## Purpose & Architecture
- While registries fully support standard dictionary-like syntax (such as `reg[Key] = val`, `del reg[Key]`, or `reg.update(...)`), 
  consumers often prefer explicit method names like `add()` or `remove()`. 
- The `PublickHelpers` mixin bridges this gap by delegating those calls safely to standard mapping methods under the hood.

## Design & Implementation Details
- **Self Type Hinting:** Uses `RandomizersRegistryProtocol` under `TYPE_CHECKING` guards to ensure robust 
  static analysis and code completion without circular imports.
- **Safe Batch Operations:** Both `remove_many` and `remove` utilize safe dictionary pop patterns (`pop(key, None)`) 
  to prevent `KeyError` exceptions when attempting to remove non-existent items.
"""