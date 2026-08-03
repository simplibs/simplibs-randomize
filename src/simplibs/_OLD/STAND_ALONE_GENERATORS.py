from datetime import date, datetime, time, timedelta
from decimal import Decimal
from pathlib import Path
from uuid import UUID

# Primitives
from .primitives.randomize_bool import randomize_bool
from .primitives.randomize_bytes import randomize_bytes
from .primitives.randomize_decimal import randomize_decimal
from .primitives.randomize_float import randomize_float
from .primitives.randomize_int import randomize_int
from .primitives.randomize_str import randomize_str

# Temporal
from .temporal.randomize_date import randomize_date
from .temporal.randomize_datetime import randomize_datetime
from .temporal.randomize_time import randomize_time
from .temporal.randomize_timedelta import randomize_timedelta

# Special
from .special.randomize_path import randomize_path
from .special.randomize_uuid import randomize_uuid


STAND_ALONE_GENERATORS = {
    # Primitives
    bool: randomize_bool,
    int: randomize_int,
    float: randomize_float,
    str: randomize_str,
    bytes: randomize_bytes,
    # Temporal
    Decimal: randomize_decimal,
    date: randomize_date,
    datetime: randomize_datetime,
    time: randomize_time,
    timedelta: randomize_timedelta,
    # Special
    Path: randomize_path,
    UUID: randomize_uuid,
}