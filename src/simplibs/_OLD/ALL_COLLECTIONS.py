from types import MappingProxyType
# Inners
from .randomize_dict import randomize_dict
from .randomize_list import randomize_list
from .randomize_set import randomize_set
from .randomize_tuple import randomize_tuple


ALL_COLLECTIONS = MappingProxyType({
    dict: randomize_dict,
    list: randomize_list,
    set: randomize_set,
    tuple: randomize_tuple,
})
