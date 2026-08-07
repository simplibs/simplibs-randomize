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


