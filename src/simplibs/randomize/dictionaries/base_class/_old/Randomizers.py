from collections.abc import Callable, Iterator, MutableMapping, Mapping, Iterable
from typing import Any, TypeVar
from collections import ChainMap
# Inners
from ._validations import validate_key_is_none, validate_value_is_not_callable
from .RandomizerBase import RandomizerBase, K, V
from .SubclassRandomizers import SubclassRandomizers
from ..USER_RANDOMIZERS import USER_RANDOMIZERS
from ..SUBCLASSES_RANDOMIZERS import SUBCLASSES_RANDOMIZERS
from ...randomizers import ALL_DEFAULT

SUBCLASSES_RANDOMIZERS = SubclassRandomizers()
USER_RANDOMIZERS = RandomizerBase()

class GlobalRandomizers(RandomizerBase):


    USER_RANDOMIZERS = RandomizerBase()
    SUBCLASSES_RANDOMIZERS = RandomizerBase()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self._randomizers: ChainMap = ChainMap(
            self.USER_RANDOMIZERS,
            self.SUBCLASSES_RANDOMIZERS,
            ALL_DEFAULT,
        )

    def __setitem__(self, key: K, value: V) -> None:
        """Stores the key-value pair after input validation."""
        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self.USER_RANDOMIZERS[key] = value
        if isinstance(key, type):
            self.SUBCLASSES_RANDOMIZERS[key] = value

    def __delitem__(self, key: K) -> None:
        """Removes an entry from the registry by key."""
        self.USER_RANDOMIZERS.pop(key, None)
        if isinstance(key, type):
            self.SUBCLASSES_RANDOMIZERS.pop(key, None)


    def subclass_search(self, value_type: Any) -> V | None:
        # If the target value is not a class, inheritance lookup is not applicable
        if not isinstance(value_type, type):
            return None

        # Iterate over registered base types to check inheritance match
        for base_type, randomizer in self.SUBCLASSES_RANDOMIZERS.items():
            if issubclass(value_type, base_type):
                return randomizer

        return None

GLOBAL_RANDOMIZERS = GlobalRandomizers()