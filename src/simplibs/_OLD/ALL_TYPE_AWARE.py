from types import MappingProxyType
# Inners
from .collections import ALL_COLLECTIONS
from .structural import ALL_STRUCTURAL


ALL_TYPE_AWARE = MappingProxyType({
    **ALL_COLLECTIONS,
    **ALL_STRUCTURAL,
})
