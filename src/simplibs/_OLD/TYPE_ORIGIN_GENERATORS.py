# collections
from .collections.randomize_dict import randomize_dict
from .collections.randomize_list import randomize_list
from .collections.randomize_set import randomize_set
from .collections.randomize_tuple import randomize_tuple



TYPE_ORIGIN_GENERATORS = {
    dict: randomize_dict,
    list: randomize_list,
    set: randomize_set,
    tuple: randomize_tuple,
}