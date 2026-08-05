from types import MappingProxyType
# Inners
from .primitives import ALL_RPRIMITIVES
from .temporal import ALL_TEMPORAL
from .special import ALL_SPECIAL


ALL_STAND_ALONE = MappingProxyType({
    **ALL_RPRIMITIVES,
    **ALL_TEMPORAL,
    **ALL_SPECIAL,
})
