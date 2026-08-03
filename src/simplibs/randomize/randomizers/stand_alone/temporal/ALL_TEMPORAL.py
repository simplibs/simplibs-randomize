from types import MappingProxyType
from datetime import date, datetime, time, timedelta
# Inners
from .randomize_date import randomize_date
from .randomize_datetime import randomize_datetime
from .randomize_time import randomize_time
from .randomize_timedelta import randomize_timedelta


ALL_TEMPORAL = MappingProxyType({
    date: randomize_date,
    datetime: randomize_datetime,
    time: randomize_time,
    timedelta: randomize_timedelta,
})
