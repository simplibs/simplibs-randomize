from datetime import date, datetime, time, timedelta
from decimal import Decimal
from pathlib import Path
from uuid import UUID
from enum import Enum
from typing import Literal, Any
from types import UnionType

# Collections
from .collections.randomize_dict import randomize_dict
from .collections.randomize_list import randomize_list
from .collections.randomize_set import randomize_set
from .collections.randomize_tuple import randomize_tuple

# Meta types
from .meta_types.randomize_any import randomize_any
from .meta_types.get_none import randomize_none

# Primitives
from .primitives.randomize_bool import randomize_bool
from .primitives.randomize_bytes import randomize_bytes
from .primitives.randomize_decimal import randomize_decimal
from .primitives.randomize_float import randomize_float
from .primitives.randomize_int import randomize_int
from .primitives.randomize_str import randomize_str

# Special
from .special.randomize_path import randomize_path
from .special.randomize_uuid import randomize_uuid

# Structural
from .structural.randomize_enum import randomize_enum
from .structural.randomize_literal import randomize_literal
from .structural.randomize_union import randomize_union

# Temporal
from .temporal.randomize_date import randomize_date
from .temporal.randomize_datetime import randomize_datetime
from .temporal.randomize_time import randomize_time
from .temporal.randomize_timedelta import randomize_timedelta


ALL_DEFAULT = {
    # Meta types
    Any: randomize_any,
    None: get_none,

    # Primitives
    bool: randomize_bool,
    int: randomize_int,
    float: randomize_float,
    str: randomize_str,
    bytes: randomize_bytes,
    Decimal: randomize_decimal,

    # Temporal
    date: randomize_date,
    datetime: randomize_datetime,
    time: randomize_time,
    timedelta: randomize_timedelta,

    # Special
    Path: randomize_path,
    UUID: randomize_uuid,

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


