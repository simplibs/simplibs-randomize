from collections.abc import Callable, Iterator, MutableMapping, Mapping, Iterable
from typing import Any, TypeVar
from collections import ChainMap
# Inners
from ._validations import validate_key_is_none, validate_value_is_not_callable
from .RandomizerBase import RandomizerBase, K, V
from .RandomizersBase import RandomizersBase
from ...randomizers import ALL_DEFAULT

GLOBAL_RANDOMIZERS = ALL_DEFAULT

class RandomizersRegistry(RandomizersBase):

    def __init__(
        self,
        fallback: Mapping[K, V] | None = None,
    ):
        if fallback:
            if not isinstance(fallback, Mapping):
                raise "Falback není slovník"


        self._user_randomizers = RandomizersBase()
        self._subclass_index = RandomizersBase()
        self._fallback = fallback

        self._randomizers: ChainMap = ChainMap(
            self._user_randomizers,
            self._subclass_index,
            self._fallback,
        )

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


    def subclass_search(self, value_type: Any) -> V | None:
        # If the target value is not a class, inheritance lookup is not applicable
        if not isinstance(value_type, type):
            return None

        # Iterate over registered base types to check inheritance match
        for base_type, randomizer in self._user_subclass_randomizers.items():
            if issubclass(value_type, base_type):
                return randomizer

        if hasattr(self._fallback, "subclass_search"):
            return self._fallback.subclass_search(value_type)

        return None
