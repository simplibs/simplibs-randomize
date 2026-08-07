from collections.abc import Callable, Iterator, MutableMapping, Mapping, Iterable
from typing import Any, TypeVar
# Inners
from ._validations import validate_key_is_none, validate_value_is_not_callable

# Annotations
# K = key type, V = value type (must be Callable)
K = TypeVar("K")
V = TypeVar("V", bound=Callable[..., Any])


class RandomizerBase(MutableMapping[K, V]):
    """Validated custom dictionary for randomizer registration."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """Initializes the registry instance and validates initial data if provided."""
        # update() automatically invokes __setitem__, triggering validation upon initialization
        self._randomizers: dict[K, V] = {}
        self.update(*args, **kwargs)

    # --------------------------------------
    # Mandatory Dunders for MutableMapping
    # --------------------------------------

    def __getitem__(self, key: K) -> V:
        """Returns the registered generator callable for the given key."""
        return self._randomizers[key]

    def __setitem__(self, key: K, value: V) -> None:
        """Stores the key-value pair after input validation."""
        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self._randomizers[key] = value

    def __delitem__(self, key: K) -> None:
        """Removes an entry from the registry by key."""
        del self._randomizers[key]

    def __iter__(self) -> Iterator[K]:
        """Returns an iterator over the registry keys."""
        return iter(self._randomizers)

    def __len__(self) -> int:
        """Returns the total number of registered items."""
        return len(self._randomizers)

    def __repr__(self) -> str:
        """Returns the text representation of the registry."""
        return f"{type(self).__name__}({self._randomizers!r})"

    # --------------------------------------
    # Explicit Public Helper Interface
    # --------------------------------------

    def add(self, key: K, value: V) -> None:
        """Adds a new randomizer to the registry (bracket notation alias).

        Args:
            key: Data type or lookup key to register the randomizer under.
            value: Generator callable returning values.

        Returns:
            None.
        """
        self[key] = value

    def add_many(self, mapping: Mapping[K, V]) -> None:
        """Adds multiple randomizers at once from a provided dictionary or mapping.

        Args:
            mapping: Dictionary or Mapping of (key, generator) pairs.

        Returns:
            None.
        """
        self.update(mapping)

    def remove(self, key: K) -> V | None:
        """Removes a specified key from the registry and returns its randomizer.

        Args:
            key: Data type or lookup key to be removed.

        Returns:
            The previously registered callable, or None if the key was not found.
        """
        return self.pop(key, None)

    def remove_many(self, keys: Iterable[K]) -> None:
        """Removes multiple keys from the registry in batch.

        Silently skips any keys that do not exist in the registry.

        Args:
            keys: Collection or iterable of keys to remove.

        Returns:
            None.
        """
        for key in keys:
            self.pop(key, None)

    def clear(self) -> None:
        """Removes all local overrides. The fallback chain is left untouched."""
        self._user_randomizers.clear()
        self._subclass_index.clear()

    def reset(self) -> None:
        """Removes all registered entries, completely clearing the registry.

        Returns:
            None.
        """
        self.clear()


_DESIGN_NOTES = """
# RandomizerBase Class

## Conceptual Overview
- Type: `MutableMapping[K, V]` Abstract Base Subclass (Custom Validated Dictionary).
- Purpose: Provides a type-safe, validating dictionary structure specifically for mapping 
  type hints or lookup keys to their corresponding randomizer generator callables.
- Role in Architecture: Serves as the fundamental building block for all dynamic, mutable 
  randomizer registries across both global runtime and isolated local contexts.

## Purpose & Architecture
`RandomizerBase` inherits from `collections.abc.MutableMapping`. By implementing the core 5 dunder 
methods (`__getitem__`, `__setitem__`, `__delitem__`, `__iter__`, `__len__`), it inherits standard Python 
dictionary behavior (like `.get()`, `.update()`, `.pop()`, `.keys()`, `.values()`, `.items()`) automatically.

Custom input validation is enforced inside `__setitem__`. Any insertion (including initial `__init__` calls 
which internally invoke `.update()`) triggers strict checks preventing `None` keys or non-callable values.

## Public Helper API
In addition to standard dictionary indexing (`reg[key] = func`), `RandomizerBase` exposes explicit high-level 
alias methods for clean programmatic manipulation:
- `add(key, value)`: Explicit alias for single key-value insertion.
- `add_many(mapping)`: Batch insertion using mapping objects.
- `remove(key)`: Safe deletion returning the popped callable or `None`.
- `remove_many(keys)`: Safe batch deletion ignoring non-existent keys.
- `reset()`: Flushes all registered generators, completely resetting the dictionary state.

## Strategic Hierarchy & Reuse
`RandomizerBase` acts as the universal storage engine used across the library:
1. **Global User Registry (`USER_RANDOMIZERS`):** Instantiated as a singleton allowing users to register 
   custom type randomizers globally via `add_randomizer` / `remove_randomizer`.
2. **Subclass Dispatcher (`SubclassRandomizers`):** Inherited by specialized registries that resolve 
   randomizers via `issubclass` inspection for object-oriented hierarchies (`SUBCLASSES_RANDOMIZERS`).
3. **Local Isolated Registries (`LocalRandomizers`):** Used inside scoped context managers and local 
   environments to shadow global definitions without mutating global state.
"""