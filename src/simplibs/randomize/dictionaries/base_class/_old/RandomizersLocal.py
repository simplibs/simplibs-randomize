from collections.abc import Callable, Iterator, MutableMapping, Mapping, Iterable
from typing import Any, TypeVar
from collections import ChainMap
# Inners
from ._validations import validate_key_is_none, validate_value_is_not_callable
from ...randomizers import ALL_DEFAULT
from .RandomizersBase import RandomizersBase
from .RandomizersRegister import RandomizersRegistry, GLOBAL_RANDOMIZERS



class LocalRandomizers(RandomizersRegistry):

    def __init__(
        self,
        fallback: Mapping[K, V] = GLOBAL_RANDOMIZERS,
    ):
        super().__init__(fallback)


