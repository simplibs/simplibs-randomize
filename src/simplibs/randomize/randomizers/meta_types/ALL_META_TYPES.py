from types import MappingProxyType
from typing import Any
from types import NoneType
# Inners
from .randomize_any import randomize_any
from .get_none import get_none


ALL_META_TYPES = MappingProxyType({
    Any: randomize_any,
    NoneType: get_none,
})
