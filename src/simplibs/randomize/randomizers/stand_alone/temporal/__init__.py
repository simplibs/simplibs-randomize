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

__all__ = [
    "ALL_TEMPORAL",
    "randomize_date",
    "randomize_datetime",
    "randomize_time",
    "randomize_timedelta",
]


_DESIGN_NOTES = """
# Temporal Stand-Alone Randomizers Sub-Package

## Purpose
Provides stand-alone randomizer functions for standard Python temporal data types 
(calendar dates, combined date-time instances, time of day, and duration intervals). 
It encapsulates time-based generation logic and exports an immutable type-to-randomizer mapping.

## Immutable Registry Design
The mapping `ALL_TEMPORAL` is wrapped inside a `types.MappingProxyType`. This ensures the 
default temporal type mappings are strictly read-only and protected against runtime mutation 
or unintended state changes.

## Exported Registry

| Component             | Type               | Description                                                                     |
| :-------------------- | :----------------- | :------------------------------------------------------------------------------ |
| `ALL_TEMPORAL`        | `MappingProxyType` | Read-only registry mapping temporal standard types to their generator functions. |
| `randomize_date`      | Function           | Generates random `datetime.date` instances within a specified date range.        |
| `randomize_datetime`  | Function           | Generates random `datetime.datetime` timestamps within a bounded range.         |
| `randomize_time`      | Function           | Generates random `datetime.time` objects bounded by min/max hour constraints.   |
| `randomize_timedelta` | Function           | Generates random `datetime.timedelta` duration intervals bounded by seconds.   |
"""