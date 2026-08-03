from types import MappingProxyType
from decimal import Decimal
# Inners
from .randomize_bool import randomize_bool
from .randomize_bytes import randomize_bytes
from .randomize_decimal import randomize_decimal
from .randomize_float import randomize_float
from .randomize_int import randomize_int
from .randomize_str import randomize_str


ALL_RPRIMITIVES = MappingProxyType({
    bool: randomize_bool,
    int: randomize_int,
    float: randomize_float,
    str: randomize_str,
    bytes: randomize_bytes,
    Decimal: randomize_decimal,
})
