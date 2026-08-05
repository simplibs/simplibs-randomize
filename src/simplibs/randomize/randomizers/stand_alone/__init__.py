from types import MappingProxyType
# Inners
from .primitives import (
    ALL_RPRIMITIVES,
    randomize_bool,
    randomize_bytes,
    randomize_decimal,
    randomize_float,
    randomize_int,
    randomize_str,
)
from .special import (
    ALL_SPECIAL,
    randomize_path,
    randomize_uuid,
)
from .temporal import (
    ALL_TEMPORAL,
    randomize_date,
    randomize_datetime,
    randomize_time,
    randomize_timedelta,
)


ALL_STAND_ALONE = MappingProxyType({
    **ALL_RPRIMITIVES,
    **ALL_TEMPORAL,
    **ALL_SPECIAL,
})

__all__ = [
    # Aggregated Registry
    "ALL_STAND_ALONE",
    # Primitives
    "ALL_RPRIMITIVES",
    "randomize_bool",
    "randomize_bytes",
    "randomize_decimal",
    "randomize_float",
    "randomize_int",
    "randomize_str",
    # Special
    "ALL_SPECIAL",
    "randomize_path",
    "randomize_uuid",
    # Temporal
    "ALL_TEMPORAL",
    "randomize_date",
    "randomize_datetime",
    "randomize_time",
    "randomize_timedelta",
]


_DESIGN_NOTES = """
# Master Stand-Alone Randomizers Aggregation Sub-Package

## Purpose
Serves as the centralized aggregation gateway for all stand-alone scalar randomizers 
(primitives, temporal instances, and special data types). It merges category-level 
read-only registries into `ALL_STAND_ALONE` and re-exports all individual functions.

## Immutable Registry Design
The consolidated mapping `ALL_STAND_ALONE` combines `ALL_RPRIMITIVES`, `ALL_TEMPORAL`, 
and `ALL_SPECIAL` into a single `types.MappingProxyType`. This guarantees that the aggregated 
standalone randomizer dispatch dictionary remains completely immutable at runtime.

## Consolidated Exported Registry

| Category       | Description                                                                                     |
| :------------- | :---------------------------------------------------------------------------------------------- |
| **Primitives** | Generator functions and registry for core scalar and string/numeric primitive types.             |
| **Special**    | Generator functions and registry for specialized standard library types (`Path`, `UUID`).        |
| **Temporal**   | Generator functions and registry for Python date, time, timestamp, and duration types.          |
| **Aggregate**  | Combined read-only mapping of all stand-alone scalar types to their randomizer callables.       |
"""