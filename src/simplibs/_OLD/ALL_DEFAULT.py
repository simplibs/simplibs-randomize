from .direct_types.primitives import ALL_RPRIMITIVES
from .direct_types.temporal import ALL_TEMPORAL
from .direct_types.special import ALL_SPECIAL
from .origin_types.collections import ALL_COLLECTIONS
from .origin_types.structural import ALL_STRUCTURAL
from .special_types.subclass_types import ALL_SUBCLASS
from .special_types.meta_types import ALL_META_TYPES

ALL_DEFAULT= {
    **ALL_RPRIMITIVES,
    **ALL_TEMPORAL,
    **ALL_SPECIAL,
    **ALL_COLLECTIONS,
    **ALL_STRUCTURAL,
    **ALL_SUBCLASS,
    **ALL_META_TYPES,

}