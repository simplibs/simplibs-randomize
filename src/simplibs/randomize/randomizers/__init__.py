from types import MappingProxyType
# Inners
from .meta_types import (
    ALL_META_TYPES,
    get_none,
    randomize_any,
)
from .stand_alone import (
    ALL_STAND_ALONE,
    ALL_RPRIMITIVES,
    ALL_SPECIAL,
    ALL_TEMPORAL,
    randomize_bool,
    randomize_bytes,
    randomize_decimal,
    randomize_float,
    randomize_int,
    randomize_str,
    randomize_path,
    randomize_uuid,
    randomize_date,
    randomize_datetime,
    randomize_time,
    randomize_timedelta,
)
from .type_aware import (
    ALL_TYPE_AWARE,
    ALL_COLLECTIONS,
    ALL_STRUCTURAL,
    randomize_dict,
    randomize_list,
    randomize_set,
    randomize_tuple,
    randomize_enum,
    randomize_literal,
    randomize_union,
)


ALL_DEFAULT = MappingProxyType({
    **ALL_META_TYPES,
    **ALL_STAND_ALONE,
    **ALL_TYPE_AWARE,
})

__all__ = [
    # Master Aggregated Registry
    "ALL_DEFAULT",
    # Meta Types Registry & Functions
    "ALL_META_TYPES",
    "get_none",
    "randomize_any",
    # Stand-Alone Aggregated & Category Registries
    "ALL_STAND_ALONE",
    "ALL_RPRIMITIVES",
    "ALL_SPECIAL",
    "ALL_TEMPORAL",
    # Stand-Alone Functions
    "randomize_bool",
    "randomize_bytes",
    "randomize_decimal",
    "randomize_float",
    "randomize_int",
    "randomize_str",
    "randomize_path",
    "randomize_uuid",
    "randomize_date",
    "randomize_datetime",
    "randomize_time",
    "randomize_timedelta",
    # Type-Aware Aggregated & Category Registries
    "ALL_TYPE_AWARE",
    "ALL_COLLECTIONS",
    "ALL_STRUCTURAL",
    # Type-Aware Functions
    "randomize_dict",
    "randomize_list",
    "randomize_set",
    "randomize_tuple",
    "randomize_enum",
    "randomize_literal",
    "randomize_union",
]


_DESIGN_NOTES = """
# Default Randomizers Master Aggregation Gateway

## Purpose
Serves as the top-level master aggregation gateway for all built-in default randomizers 
(meta-types, standalone scalars, and type-aware structural/collection generators). 
It merges all category-level mapping proxies into the master dictionary `ALL_DEFAULT` 
and re-exports all leaf-level randomizers in a unified public interface.

## Immutable Master Registry Design
The consolidated dictionary `ALL_DEFAULT` combines `ALL_META_TYPES`, `ALL_STAND_ALONE`, 
and `ALL_TYPE_AWARE` into a single, top-level `types.MappingProxyType`. This ensures the entire 
default type-to-randomizer lookup map is completely immutable at runtime.

## Consolidated Exported Registry

| Category          | Description                                                                                     |
| :---------------- | :---------------------------------------------------------------------------------------------- |
| **Meta Types**    | Fallback generators and registries for typing markers like `Any` and `NoneType`.                |
| **Stand-Alone**   | Generators and registries for scalar primitives, temporal types, and specialized standard types.|
| **Type-Aware**    | Generators and registries for generic container collections and structural typing constructs.    |
| **Master Default**| Combined immutable mapping of all default Python types to their default randomizer callables.   |
"""