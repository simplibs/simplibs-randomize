from types import MappingProxyType
# Inners
from .collections.ALL_COLLECTIONS import ALL_COLLECTIONS
from .structural.ALL_STRUCTURAL import ALL_STRUCTURAL


ALL_TYPE_AWARE = MappingProxyType({
    **ALL_COLLECTIONS,
    **ALL_STRUCTURAL,
})
