from enum import Enum
from typing import Literal
from types import UnionType

# Collections
from .collections.randomize_dict import randomize_dict
from .collections.randomize_list import randomize_list
from .collections.randomize_set import randomize_set
from .collections.randomize_tuple import randomize_tuple

# Structural
from .structural.randomize_enum import randomize_enum
from .structural.randomize_literal import randomize_literal
from .structural.randomize_union import randomize_union



NEED_VALUE_TYPE = {

    # Collections (origin-based)
    dict: randomize_dict,
    list: randomize_list,
    set: randomize_set,
    tuple: randomize_tuple,

    # Structural
    Enum: randomize_enum,          # subclass-based
    Literal: randomize_literal,    # origin-based
    UnionType: randomize_union,    # origin-based
}


