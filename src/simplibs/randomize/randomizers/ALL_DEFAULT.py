from types import MappingProxyType
# Inners
from .meta_types import ALL_META_TYPES
from .stand_alone import ALL_STAND_ALONE
from .type_aware import ALL_TYPE_AWARE


ALL_DEFAULT = MappingProxyType({
    **ALL_META_TYPES,
    **ALL_STAND_ALONE,
    **ALL_TYPE_AWARE,
})
