from collections.abc import Callable, Iterator, MutableMapping, Mapping, Iterable
from typing import Any, TypeVar
from collections import ChainMap
# Inners
from ._validations import validate_key_is_none, validate_value_is_not_callable
from .RandomizerBase import RandomizerBase, K, V
from .RandomizersBase import RandomizersBase
from ...randomizers import ALL_DEFAULT

GLOBAL_RANDOMIZERS = ALL_DEFAULT

class RandomizersRegistry:

    def __init__(
        self,
        fallback: Mapping[K, V] = ALL_DEFAULT,
    ):
        if fallback:
            if fallback is not ALL_DEFAULT and not isinstance(fallback, RandomizersRegistry):
                raise TypeError("Falback není podporovaný typ")

        self._user_randomizers = RandomizersBase()
        self._user_subclass_randomizers = RandomizersBase()
        self._fallback = fallback


    def __setitem__(self, key: K, value: V) -> None:
        """Stores the key-value pair after input validation."""

        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self._user_randomizers[key] = value
        if isinstance(key, type):
            self._user_subclass_randomizers[key] = value


    def __delitem__(self, key: K) -> None:
        """Removes an entry from the registry by key."""

        self._user_randomizers.pop(key, None)
        if isinstance(key, type):
            self._user_subclass_randomizers.pop(key, None)


    def __getitem__(self, key: K) -> V:
        """Returns the registered generator callable for the given key."""

        if key in self._user_randomizers:
            return self._user_randomizers[key]

        if key in self._user_subclass_randomizers:
            return self._user_subclass_randomizers[key]

        return self._fallback[key]


    def __contains__(self, key: object) -> bool:
        return (
            key in self._user_randomizers
            or key in self._user_subclass_randomizers
            or key in self._fallback
        )

    def __iter__(self) -> Iterator[K]:
        """Returns an iterator over the registry keys."""

    def __len__(self) -> int:
        """Returns the total number of registered items."""

    def __repr__(self) -> str:
        """Returns the text representation of the registry."""

    def subclass_search(
        self,
        value_type: Any,
    ) -> V | None:

        if not isinstance(value_type, type):
            return None

        for base_type, randomizer in self._user_subclass_randomizers.items():
            if issubclass(value_type, base_type):
                return randomizer

        if hasattr(self._fallback, "subclass_search"):
            return self._fallback.subclass_search(value_type)

        return None
